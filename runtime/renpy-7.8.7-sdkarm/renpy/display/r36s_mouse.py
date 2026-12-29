
import math
import json
import os
import time
import renpy
import pygame_sdl2 as pygame

active = False
x = None
y = None
axes = [0.0, 0.0]
held = set()
captured = set()
last_activity = 0.0
last_tick = 0.0

DEADZONE = 0.12
TIMEOUT = 5.0
SPEED = 0.85

SETTINGS_PATH = "/storage/renpy/config/mouse-settings.json"

DEFAULTS = {
    "sensitivity": 1.0,
    "size": 1.35,
    "timeout": 5
}

OPTIONS = {
    "sensitivity": (0.6, 1.0, 1.4, 2.0),
    "size": (1.0, 1.35, 1.7),
    "timeout": (3, 5, 10, 0)
}

settings = DEFAULTS.copy()
fast_timer = False
settings_error = False

try:
    with open(SETTINGS_PATH, "r") as f:
        loaded = json.load(f)

    for key, values in OPTIONS.items():
        if loaded.get(key) in values:
            settings[key] = loaded[key]

except (IOError, OSError, ValueError, AttributeError):
    pass

def save_settings():
    global settings_error

    try:
        with open(SETTINGS_PATH + ".tmp", "w") as f:
            json.dump(settings, f, indent=2)

        os.rename(SETTINGS_PATH + ".tmp", SETTINGS_PATH)
        settings_error = False

    except (IOError, OSError):
        settings_error = True

def cycle_setting(key, direction=1):
    values = OPTIONS[key]
    index = values.index(settings[key])
    settings[key] = values[(index + direction) % len(values)]
    save_settings()

def reset_settings():
    settings.update(DEFAULTS)
    save_settings()

def sync_timer():
    global fast_timer

    needed = active and math.hypot(*axes) > DEADZONE

    if needed == fast_timer:
        return

    event = renpy.display.core.R36S_MOUSE_TICK

    pygame.time.set_timer(event, 16 if needed else 0)

    if not needed:
        pygame.event.clear([event])

    fast_timer = needed


PORT_SCREENS = (
    "r36s_port_menu",
    "r36s_controls",
    "r36s_mouse_settings",
    "r36s_keyboard",
    "r36s_display_settings",
    "r36s_language_menu",
    "r36s_files",
    "r36s_editor",
    "r36s_file_actions",
    "r36s_folder_actions",
    "r36s_file_delete",
    "r36s_folder_delete",
    "r36s_file_reader",
    "r36s_file_restart",
    "r36s_quit_confirm",
    "r36s_restart_confirm",
)

def blocked():
    interface = renpy.display.interface

    if interface is None or not interface.keyboard_focused:
        return True

    return any(
        renpy.display.screen.get_screen(name) is not None
        for name in PORT_SCREENS
    )

def position():
    return int(x or 0), int(y or 0)

def post_mouse(kind, button=None, rel=(0, 0)):
    px, py = position()

    physical = renpy.display.draw.untranslate_point(px, py)

    data = {
        "pos": tuple(map(int, physical)),
        "r36s_virtual": True,
        "r36s_pos": (px, py),
        "touch": False,
    }

    if kind == pygame.MOUSEMOTION:
        data["rel"] = rel
        data["buttons"] = (
            1 in held, 2 in held, 3 in held
        )
    else:
        data["button"] = button

    pygame.event.post(pygame.event.Event(kind, data))

def activate():
    global active, x, y, last_activity, last_tick

    if not active:
        if x is None or y is None:
            x = renpy.config.screen_width / 2
            y = renpy.config.screen_height / 2

        active = True
        last_tick = renpy.display.core.get_time()

    last_activity = renpy.display.core.get_time()

def deactivate():
    global active

    for button in tuple(held):
        held.discard(button)
        post_mouse(pygame.MOUSEBUTTONUP, button)

    active = False
    axes[:] = [0.0, 0.0]

def axis_event(name, value):
    if name not in ("leftx", "lefty"):
        return False

    if blocked():
        deactivate()
        return False

    index = 0 if name == "leftx" else 1
    axes[index] = max(-1.0, min(1.0, value / 32767.0))

    if math.hypot(*axes) > DEADZONE:
        activate()

    return True

def button_event(name, pressed):
    global last_activity

    if not pressed and name in captured:
        captured.discard(name)

        button = 1 if name == "a" else 3

        if button in held:
            held.discard(button)
            post_mouse(pygame.MOUSEBUTTONUP, button)

        return True

    if blocked():
        deactivate()
        return False

    if name.startswith("dp") or name in (
        "y", "start", "back",
        "leftshoulder", "rightshoulder"
    ):
        if pressed:
            deactivate()

        return False

    if not active or name not in ("a", "b"):
        return False

    if pressed:
        button = 1 if name == "a" else 3
        captured.add(name)
        held.add(button)
        last_activity = renpy.display.core.get_time()
        post_mouse(pygame.MOUSEBUTTONDOWN, button)

    return True

def periodic():
    global x, y, last_tick, last_activity

    if not active:
        return

    if blocked():
        deactivate()
        return

    now = renpy.display.core.get_time()
    dt = min(now - last_tick, 0.1)
    last_tick = now

    magnitude = math.hypot(*axes)

    if magnitude > DEADZONE:
        strength = (
            min(magnitude, 1.0) - DEADZONE
        ) / (1.0 - DEADZONE)

        velocity = renpy.config.screen_width * SPEED * settings["sensitivity"]
        velocity *= strength ** 1.5

        old_x, old_y = position()

        x += axes[0] / magnitude * velocity * dt
        y += axes[1] / magnitude * velocity * dt

        x = max(0, min(renpy.config.screen_width - 1, x))
        y = max(0, min(renpy.config.screen_height - 1, y))

        px, py = position()

        last_activity = now

        if (px, py) != (old_x, old_y):
            post_mouse(
                pygame.MOUSEMOTION,
                rel=(px-old_x, py-old_y)
            )

    elif (
        not held
        and settings["timeout"] > 0
        and now - last_activity >= settings["timeout"]
    ):
        deactivate()

class Cursor(renpy.display.core.Displayable):

    def __init__(self):
        super(Cursor, self).__init__()
        self.image = None
        self.last_active = False
        self.scaled_image = None
        self.scaled_size = None

    def render(self, width, height, st, at):
        self.last_active = active
        rv = renpy.display.render.Render(width, height)

        if active:
            if self.image is None:
                self.image = renpy.store.renpy.displayable(
                    "r36s_assets/cursor.png"
                )

            size = max(
                18, int(renpy.config.screen_width * 0.035 * settings["size"])
            )

            if self.scaled_size != size:
                self.scaled_image = renpy.display.transform.Transform(
                    self.image,
                    xysize=(size, size)
                )
                self.scaled_size = size

            image = self.scaled_image

            cr = renpy.display.render.render(image, size, size, st, at)

            rv.blit(cr, position())

        return rv
