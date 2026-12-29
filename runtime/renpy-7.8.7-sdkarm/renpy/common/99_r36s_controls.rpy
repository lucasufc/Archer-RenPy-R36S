
init 1000 python:

    def r36s_game_shortcut(kind):

        for name in (
            "r36s_port_menu", "r36s_controls",
            "r36s_mouse_settings",
            "r36s_keyboard", "r36s_files",
            "r36s_editor", "r36s_display_settings",
            "r36s_language_menu", "r36s_quit_confirm",
            "r36s_restart_confirm"
        ):
            if renpy.display.screen.get_screen(name):
                return

        if kind in ("save", "load"):
            if renpy.has_screen(kind):
                action = ShowMenu(kind)
                if action.get_sensitive():
                    action()
            else:
                renpy.notify(r36s_t("Screen unavailable in this game."))
            return

        if kind == "quick_save":
            action = QuickSave()
        else:
            action = QuickLoad(confirm=False)

        if renpy.is_sensitive(action):
            renpy.run(action)

    config.pad_bindings.update({
        "pad_rightshoulder_press": ["r36s_save"],
        "pad_leftshoulder_press": ["r36s_load"],
        "pad_righttrigger_pos": ["r36s_quick_save"],
        "pad_lefttrigger_pos": ["r36s_quick_load"],
        "repeat_pad_rightshoulder_press": [],
        "repeat_pad_leftshoulder_press": [],
        "repeat_pad_righttrigger_pos": [],
        "repeat_pad_lefttrigger_pos": []
    })

    config.underlay.insert(0, renpy.Keymap(
        r36s_save=Function(r36s_game_shortcut,"save"),
        r36s_load=Function(r36s_game_shortcut,"load"),
        r36s_quick_save=Function(r36s_game_shortcut,"quick_save"),
        r36s_quick_load=Function(r36s_game_shortcut,"quick_load")
    ))


init 1100 python:

    # R36S FN skip
    config.pad_bindings["pad_guide_press"] = ["skip"]
    config.pad_bindings["pad_guide_release"] = ["stop_skipping"]
    config.pad_bindings["repeat_pad_guide_press"] = []

