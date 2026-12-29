init 990 python:
    import os as _r36s_os

    class R36SFiles:
        def __init__(self):
            self.root = ""
            self.current = ""
            self.selected = None
            self.entries = []
            self.page = 0
            self.page_size = 6
            self.message = ""
            self.reader = ""
            self.reader_title = ""

        def checked(self, path):
            path = _r36s_os.path.abspath(path)
            real = _r36s_os.path.realpath(path)

            if real != self.root and not real.startswith(
                self.root.rstrip("/") + "/"
            ):
                raise ValueError("Access denied.")

            if path != real:
                raise ValueError("Symbolic links are not supported.")

            return real

        def open(self):
            self.root = _r36s_os.path.realpath(
                config.basedir
            )
            self.current = self.root
            self.page = 0
            self.message = ""
            self.refresh()
            renpy.show_screen("r36s_files")

        def refresh(self):
            self.entries = []
            self.selected = None

            try:
                current = self.checked(self.current)

                for name in _r36s_os.listdir(current):
                    path = _r36s_os.path.join(current, name)

                    if _r36s_os.path.islink(path):
                        continue

                    if name.startswith("."):
                        continue

                    self.entries.append((
                        name,
                        _r36s_os.path.isdir(path)
                    ))

                self.entries.sort(
                    key=lambda x: (not x[1], x[0].lower())
                )

            except Exception as e:
                self.message = str(e)

            self.page = min(
                self.page,
                self.page_count() - 1
            )

        def page_count(self):
            return max(
                1,
                (len(self.entries) + self.page_size - 1)
                // self.page_size
            )

        def visible(self):
            start = self.page * self.page_size
            return self.entries[start:start + self.page_size]

        def change_page(self, amount):
            self.page = max(
                0,
                min(self.page + amount, self.page_count() - 1)
            )

        def relative(self):
            return "/" + _r36s_os.path.relpath(
                self.current, self.root
            ).replace(".", "", 1) if self.current == self.root else \
                "/" + _r36s_os.path.relpath(
                    self.current, self.root
                )

        def up(self):
            if self.current != self.root:
                self.current = self.checked(
                    _r36s_os.path.dirname(self.current)
                )
                self.page = 0
                self.message = ""
                self.refresh()

        def choose(self, name, is_dir):
            try:
                path = self.checked(
                    _r36s_os.path.join(self.current, name)
                )

                if is_dir:
                    self.current = path
                    self.page = 0
                    self.message = ""
                    self.refresh()
                else:
                    self.selected = path
                    renpy.show_screen("r36s_file_actions")

            except Exception as e:
                self.message = str(e)

        def open_item(self, name, is_dir):
            if is_dir:
                self.choose(name, True)
                return

            try:
                self.selected = self.checked(
                    _r36s_os.path.join(self.current, name)
                )
                self.read()

            except Exception as e:
                self.message = str(e)

        def folder_options(self, name):
            try:
                path = self.checked(
                    _r36s_os.path.join(self.current, name)
                )

                if not _r36s_os.path.isdir(path):
                    raise ValueError("Not a directory.")

                self.selected = path
                renpy.show_screen("r36s_folder_actions")

            except Exception as e:
                self.message = str(e)

        def open_selected_folder(self):
            if self.selected:
                self.choose(
                    _r36s_os.path.basename(self.selected),
                    True
                )

        def delete_folder(self):
            try:
                path = self.checked(self.selected)

                if path == self.root:
                    raise ValueError("Cannot delete root.")

                _r36s_os.rmdir(path)

                self.message = "Folder deleted."
                renpy.show_screen("r36s_file_restart")

            except Exception as e:
                self.message = str(e)

            self.refresh()

        def reader_pages(self):
            import textwrap

            width = max(
                20,
                int(config.screen_width / 13) - 4
            )

            lines = []

            for line in self.reader.splitlines():
                lines.extend(
                    textwrap.wrap(
                        line,
                        width=width,
                        replace_whitespace=False
                    ) or [""]
                )

            count = max(
                4,
                int(config.screen_height * 0.55 / 28)
            )

            return [
                "\n".join(lines[i:i + count])
                for i in range(0, len(lines), count)
            ] or [""]

        def valid_name(self, name):
            name = name.strip()

            if not name or name in (".", ".."):
                raise ValueError("Invalid filename.")

            if "/" in name or "\\" in name:
                raise ValueError("Invalid filename.")

            if name.startswith("."):
                raise ValueError("Hidden files are not supported.")

            if any(ord(c) < 32 for c in name):
                raise ValueError("Invalid filename.")

            return name

        def delete(self):
            try:
                path = self.checked(self.selected)

                if not _r36s_os.path.isfile(path):
                    raise ValueError("Not a regular file.")

                _r36s_os.remove(path)
                self.message = "File deleted."
                renpy.show_screen("r36s_file_restart")

            except Exception as e:
                self.message = str(e)

            self.refresh()

        def rename(self, name):
            try:
                name = self.valid_name(name)
                source = self.checked(self.selected)
                target = self.checked(
                    _r36s_os.path.join(self.current, name)
                )

                if _r36s_os.path.lexists(target):
                    raise ValueError("Filename already exists.")

                if not (
                    _r36s_os.path.isfile(source)
                    or _r36s_os.path.isdir(source)
                ):
                    raise ValueError("Invalid file or folder.")

                _r36s_os.rename(source, target)
                self.message = "File renamed."
                self.refresh()
                return True

            except Exception as e:
                self.message = str(e)

            self.refresh()

        def create(self, name, content=""):
            try:
                name = self.valid_name(name)
                path = self.checked(
                    _r36s_os.path.join(self.current, name)
                )

                fd = _r36s_os.open(
                    path,
                    _r36s_os.O_WRONLY |
                    _r36s_os.O_CREAT |
                    _r36s_os.O_EXCL |
                    _r36s_os.O_NOFOLLOW,
                    0o644
                )

                with _r36s_os.fdopen(fd, "wb") as f:
                    f.write(content.encode("utf-8"))

                self.message = "File created."
                self.refresh()
                return True

            except Exception as e:
                self.message = str(e)

            self.refresh()

        def read(self):
            try:
                path = self.checked(self.selected)

                if not _r36s_os.path.isfile(path):
                    raise ValueError("Not a regular file.")

                with open(path, "rb") as f:
                    data = f.read(32769)

                if b"\x00" in data:
                    raise ValueError("Binary file.")

                truncated = len(data) > 32768
                data = data[:32768]

                try:
                    self.reader = data.decode("utf-8-sig")
                except UnicodeDecodeError:
                    self.reader = data.decode("latin-1")

                if truncated:
                    self.reader += "\n\n[Preview truncated]"

                self.reader_title = _r36s_os.path.basename(path)
                renpy.show_screen("r36s_file_reader")

            except Exception as e:
                self.message = str(e)

    r36s_files = R36SFiles()


screen r36s_files():
    modal True
    zorder 1150
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 0.9
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    default cursor = 0
    default region = "list"
    default control = 0

    $ w = config.screen_width
    $ h = config.screen_height
    $ items = r36s_files.entries
    $ n = len(items)
    $ count = r36s_files.page_size
    $ cursor = min(max(0, cursor), max(0, n-1))
    $ page = cursor // count
    $ last_page = max(0, (n-1)//count)
    $ header = ["new"] + (["bottom"] if page < last_page else [])
    $ footer = (["top", "prev"] if page > 0 else []) + (["next"] if page < last_page else [])
    $ active_region = "header" if not n or (region == "footer" and not footer) else region
    $ controls = header if active_region == "header" else footer
    $ control = min(max(0,control), max(0,len(controls)-1))

    key "pad_leftshoulder_press" action Show("r36s_editor")

    if active_region == "list":

        key "focus_up" action (
            SetScreenVariable("cursor", cursor-1)
            if cursor > 0 else
            [SetScreenVariable("region", "header"), SetScreenVariable("control", 0)]
        )

        key "focus_down" action (
            SetScreenVariable("cursor", cursor+1)
            if cursor < n-1 else
            [SetScreenVariable("region", "footer" if footer else "header"), SetScreenVariable("control", 0)]
        )

        key "focus_left" action SetScreenVariable("cursor", r36s_jump(items,cursor,-1))
        key "focus_right" action SetScreenVariable("cursor", r36s_jump(items,cursor,1))

        if n:
            if items[cursor][1]:
                key "button_select" action [Function(r36s_files.open_item, *items[cursor]), SetScreenVariable("cursor", 0)]
            else:
                key "button_select" action Function(r36s_files.open_item, *items[cursor])

            key "button_alternate" action Function(
                r36s_files.folder_options if items[cursor][1] else r36s_files.choose,
                *([items[cursor][0]] if items[cursor][1] else [items[cursor][0],False])
            )

    else:

        key "focus_left" action SetScreenVariable("control",max(0,control-1))
        key "focus_right" action SetScreenVariable("control",min(len(controls)-1,control+1))

        key "focus_up" action [
            SetScreenVariable("region","list" if n else "header"),
            SetScreenVariable("cursor",min(n-1,(page+1)*count-1) if n else 0)
        ]

        key "focus_down" action [
            SetScreenVariable("region","list" if n else "header"),
            SetScreenVariable("cursor",page*count)
        ]

        key "button_alternate" action NullAction()

        if controls:
            $ selected_control = controls[control]

            if selected_control == "new":
                key "button_select" action Show("r36s_editor")
            elif selected_control == "bottom":
                key "button_select" action [SetScreenVariable("cursor",n-1),SetScreenVariable("region","list")]
            elif selected_control == "top":
                key "button_select" action [SetScreenVariable("cursor",0),SetScreenVariable("region","list")]
            elif selected_control == "prev":
                key "button_select" action [SetScreenVariable("cursor",max(0,(page-1)*count)),SetScreenVariable("region","list")]
            elif selected_control == "next":
                key "button_select" action [SetScreenVariable("cursor",min(n-1,(page+1)*count)),SetScreenVariable("region","list")]

    if r36s_files.current != r36s_files.root:
        key "game_menu" action [Function(r36s_files.up),SetScreenVariable("cursor",0),SetScreenVariable("region","list")]
    else:
        key "game_menu" action [Hide("r36s_files"),Show("r36s_port_menu")]

    key "r36s_menu" action Hide("r36s_files")

    add Solid("#10141c")

    fixed:

        hbox:
            xpos ui_px(12) ypos ui_px(8) spacing ui_px(10)

            add "r36s_assets/icon_folder.png":
                xysize (ui_px(34), ui_px(34))
                yalign 0.5

            text r36s_t("File explorer"):
                size ui_px(28)
                color "#ffffff"
                yalign 0.5

        hbox:
            xpos ui_px(12) ypos ui_px(46) spacing ui_px(12)

            for letter, description in [("a","Open"),("x","Options"),("b","Back"),("y","Exit")]:
                hbox:
                    spacing ui_px(4)
                    add ("r36s_assets/button_"+letter+".png") xysize (ui_px(24), ui_px(24))
                    text r36s_t(description) size ui_px(18) color "#ffffff"

        add Solid("#303846") xpos ui_px(12) ypos ui_px(76) xysize (w-ui_px(24), ui_px(2))

        text r36s_files.relative().replace("{","{{"):
            xpos ui_px(12) ypos ui_px(90)
            size ui_px(18) color "#aabbd0"
            substitute False
            xmaximum int(w*.40)

        hbox:
            xalign 1.0 xoffset ui_px(-12) ypos ui_px(82) spacing ui_px(5)

            textbutton r36s_t("+ New file"):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                background Solid("#2563eb" if active_region == "header" and control == 0 else "#303846")
                action Show("r36s_editor")

            if "bottom" in header:
                button:
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    background Solid("#2563eb" if active_region == "header" and control == 1 else "#303846")
                    action [SetScreenVariable("cursor",n-1),SetScreenVariable("region","list")]
                    add "r36s_assets/icon_bottom.png" xysize (ui_px(24), ui_px(24))

        vbox:
            xpos ui_px(12) ypos ui_px(132) spacing ui_px(4) xsize w-ui_px(24)

            for i in range(page*count,min(n,(page+1)*count)):
                $ name,is_dir = items[i]

                button:
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    background Solid("#2563eb" if active_region == "list" and i == cursor else "#1c2430")
                    xfill True
                    ysize int((h-ui_px(195))/count)-ui_px(4)

                    action [SetScreenVariable("cursor",0 if is_dir else i),SetScreenVariable("region","list"),Function(r36s_files.open_item,name,is_dir)]

                    alternate Function(
                        r36s_files.folder_options if is_dir else r36s_files.choose,
                        *([name] if is_dir else [name,False])
                    )

                    hbox:
                        xalign 0.0 yalign 0.5 spacing ui_px(10)
                        add ("r36s_assets/icon_folder.png" if is_dir else "r36s_assets/file.png") xysize (ui_px(26), ui_px(24))
                        text name.replace("{","{{") size ui_px(22) color "#ffffff" substitute False xalign 0.0

            if not n:
                text r36s_t("Empty folder") color "#aabbd0" size ui_px(20)

        if n > count:
            hbox:
                xalign 0.5 yalign 1.0 yoffset ui_px(-8) spacing ui_px(10)

                if "top" in footer:
                    button:
                        style "r36s_button"
                        padding (ui_px(12), ui_px(4))
                        background Solid("#2563eb" if active_region == "footer" and footer[control] == "top" else "#303846")
                        action [SetScreenVariable("cursor",0),SetScreenVariable("region","list")]
                        add "r36s_assets/icon_top.png" xysize (ui_px(24), ui_px(24))

                if "prev" in footer:
                    textbutton "<":
                        style "r36s_button"
                        padding (ui_px(12), ui_px(4))
                        text_style "r36s_button_text"
                        text_size ui_px(22)
                        background Solid("#2563eb" if active_region == "footer" and footer[control] == "prev" else "#303846")
                        action [SetScreenVariable("cursor",max(0,(page-1)*count)),SetScreenVariable("region","list")]

                text ("%d / %d" % (page+1,last_page+1)):
                    size ui_px(18) color "#ffffff" yalign 0.5

                if "next" in footer:
                    textbutton ">":
                        style "r36s_button"
                        padding (ui_px(12), ui_px(4))
                        text_style "r36s_button_text"
                        text_size ui_px(22)
                        background Solid("#2563eb" if active_region == "footer" and footer[control] == "next" else "#303846")
                        action [SetScreenVariable("cursor",min(n-1,(page+1)*count)),SetScreenVariable("region","list")]

        text r36s_t(r36s_files.message).replace("{","{{"):
            xpos ui_px(12) ypos h-ui_px(62)
            size ui_px(16) color "#aabbd0"
            substitute False


init 991 python:
    def r36s_jump(items, cursor, direction):
        if not items:
            return 0
        group = items[cursor][0][0].lower()
        i = cursor + direction
        while 0 <= i < len(items) and items[i][0][0].lower() == group:
            i += direction
        if not 0 <= i < len(items):
            return cursor
        if direction < 0:
            while i > 0 and items[i-1][0][0].lower() == items[i][0][0].lower():
                i -= 1
        return i

screen r36s_file_actions():
    modal True
    zorder 1170
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action Hide("r36s_file_actions")

    key "r36s_menu" action [
        Hide("r36s_file_actions"),
        Hide("r36s_files")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.85)
        padding (ui_px(16), ui_px(16))

        vbox:
            spacing ui_px(8)

            text _r36s_os.path.basename(
                r36s_files.selected or ""
            ):
                size ui_px(24)
                color "#ffffff"
                substitute False

            textbutton r36s_t('Read text'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action [
                    Hide("r36s_file_actions"),
                    Function(r36s_files.read)
                ]

            textbutton r36s_t('Rename'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_file_actions"),
                    Show("r36s_editor", rename=True)
                ]

            textbutton r36s_t('Delete'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_file_actions"),
                    Show("r36s_file_delete")
                ]

            textbutton r36s_t('Cancel'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action Hide("r36s_file_actions")


screen r36s_file_delete():
    modal True
    zorder 1180
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action Hide("r36s_file_delete")

    key "r36s_menu" action [
        Hide("r36s_file_delete"),
        Hide("r36s_files")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.85)
        padding (ui_px(20), ui_px(20))

        vbox:
            spacing ui_px(12)

            text r36s_t('Permanently delete this file?'):
                color "#ffffff"
                size ui_px(24)

            text r36s_t('Make sure you have saved your game before deleting files.'):
                color "#aabbd0"
                size ui_px(18)

            text _r36s_os.path.basename(
                r36s_files.selected or ""
            ):
                color "#ff9999"
                size ui_px(22)
                substitute False

            textbutton r36s_t('Cancel'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action Hide("r36s_file_delete")

            textbutton r36s_t('Delete permanently'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_file_delete"),
                    Function(r36s_files.delete)
                ]


screen r36s_file_reader():
    modal True
    zorder 1180
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 0.9
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    default reader_page = 0

    $ pages = r36s_files.reader_pages()

    key "game_menu" action Hide("r36s_file_reader")

    key "r36s_menu" action [
        Hide("r36s_file_reader"),
        Hide("r36s_files")
    ]

    add Solid("#10141c")

    frame:
        background Solid("#10141c")
        xfill True
        yfill True
        padding (ui_px(16), ui_px(12))

        vbox:
            spacing ui_px(8)

            text r36s_files.reader_title.replace("{", "{{"):
                color "#ffffff"
                size ui_px(24)
                substitute False

            frame:
                background Solid("#080b10")
                xfill True
                ysize int(config.screen_height * 0.65)
                padding (ui_px(8), ui_px(8))

                text pages[reader_page].replace("{", "{{"):
                    color "#eeeeee"
                    size ui_px(22)
                    substitute False
                    slow False

            hbox:
                spacing ui_px(8)

                textbutton r36s_t('Prev'):
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    text_style "r36s_button_text"
                    text_size ui_px(22)
                    sensitive reader_page > 0
                    action SetScreenVariable(
                        "reader_page", reader_page - 1
                    )

                text ("%d / %d" % (
                    reader_page + 1, len(pages)
                )):
                    color "#ffffff"
                    size ui_px(20)
                    yalign 0.5

                textbutton r36s_t('Next'):
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    text_style "r36s_button_text"
                    text_size ui_px(22)
                    default_focus True
                    sensitive reader_page + 1 < len(pages)
                    action SetScreenVariable(
                        "reader_page", reader_page + 1
                    )

                textbutton r36s_t('Back'):
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    text_style "r36s_button_text"
                    text_size ui_px(22)
                    action Hide("r36s_file_reader")


init 991 python:
    def r36s_kb_escape(s):
        return s.replace("{", "{{").replace("[", "[[")

    def r36s_kb_edit(target, value, pos, op, char=""):
        pos = max(0, min(len(value), pos))
        if op == "insert":
            value = value[:pos] + char + value[pos:]
            pos += len(char)
        elif op == "delete" and pos:
            value = value[:pos-1] + value[pos:]
            pos -= 1
        elif op == "left":
            pos = max(0, pos-1)
        elif op == "right":
            pos = min(len(value), pos+1)
        return [SetScreenVariable(target, value), SetScreenVariable(target + "_pos", pos)]

screen r36s_kb_key(label, act, kw, kh, u, ico=None, kind="normal", focus_color="blue", enabled=True, initial=False):
    button:
        style "r36s_button"
        xysize (kw, kh)
        padding (0, 0)
        background Frame("r36s_assets/kb_" + kind + ".png", 8, 8)
        hover_background Frame("r36s_assets/kb_" + focus_color + ".png", 8, 8)
        insensitive_background Frame("r36s_assets/kb_disabled.png", 8, 8)
        sensitive enabled
        default_focus initial
        action act
        hbox:
            align (.5, .5)
            spacing int(5*u)
            if ico:
                add ("r36s_assets/kb_" + ico + ".png") xysize (int(24*u), int(24*u)) yalign .5
            if label:
                text label size int(21*u) color "#ffffff" yalign .5 substitute False

screen r36s_editor(rename=False):
    modal True
    zorder 1250
    default step = 1
    default name = _r36s_os.path.basename(r36s_files.selected or "") if rename else ""
    default extension = ".txt"
    default custom = ""
    default content = ""
    default name_pos = len(name)
    default custom_pos = 0
    default content_pos = 0
    default field = "name"
    default upper = False
    default symbols = False
    $ w = config.screen_width
    $ h = config.screen_height
    $ u = min(w/640.0,h/480.0)
    $ gap = max(2,int(4*u))
    $ kw = int((w-24*u-9*gap)/10)
    $ kh = int(h*.080)
    $ full_name = name if rename else name + (custom if custom.startswith(".") else "." + custom) if extension == "Custom" and custom else name + ("" if extension in ("None", "Custom") else extension)
    $ target = "content" if step == 2 else field
    $ value = content if step == 2 else custom if field == "custom" else name
    $ pos = content_pos if step == 2 else custom_pos if field == "custom" else name_pos
    $ preview = r36s_kb_escape(value[max(0,pos-36):pos] + "|" + value[pos:pos+24])
    $ valid = bool(name.strip()) and (rename or extension != "Custom" or bool(custom.strip()))
    key "game_menu" action (SetScreenVariable("step", 1) if step == 2 else Hide("r36s_editor"))
    key "r36s_menu" action Hide("r36s_editor")
    add Solid("#10141c")
    fixed:
        vbox:
            xpos int(12*u) ypos int(6*u)
            spacing gap
            text (r36s_t("Rename") if rename else ("Nome e extensão do arquivo  1/2" if r36s_language == "pt" else "Filename and extension  1/2") if step == 1 else ("Conteúdo do arquivo  2/2" if r36s_language == "pt" else "File contents  2/2")) size int(26*u) color "#ffffff"
            if step == 1:
                use r36s_kb_key(r36s_t("Filename") + ": " + r36s_kb_escape(name[:36]), SetScreenVariable("field","name"), int(w-24*u), kh, u, kind="active" if field == "name" else "function")
                if not rename:
                    hbox:
                        spacing gap
                        for ext in [".txt", ".chr", ".json", ".log", "None", "Custom"]:
                            use r36s_kb_key(r36s_t(ext), [SetScreenVariable("extension",ext),SetScreenVariable("field","custom" if ext == "Custom" else "name")], int((w-24*u-5*gap)/6), kh, u, kind="active" if extension == ext else "function")
                    if extension == "Custom":
                        use r36s_kb_key(r36s_t("Extension") + ": " + r36s_kb_escape(custom[:24]), SetScreenVariable("field","custom"), int(w-24*u), kh, u, kind="active" if field == "custom" else "function")
            else:
                text r36s_kb_escape(full_name) size int(20*u) color "#aabbd0" substitute False
            frame:
                background Solid("#080b10")
                xsize int(w-24*u)
                ysize int(h*.075 if step == 1 else h*.14)
                padding (int(6*u),0)
                text preview size int(20*u) color "#ffffff" substitute False
        vbox:
            xalign .5
            ypos int(h*.42)
            spacing gap
            for row in (["1234567890", "!@#$%&*()-", "_+=.,:;?/'"] if symbols else ["1234567890", "qwertyuiop", "asdfghjkl"]):
                hbox:
                    xalign .5 spacing gap
                    for char in row:
                        $ letter = char.upper() if upper else char
                        use r36s_kb_key(r36s_kb_escape(letter), r36s_kb_edit(target,value,pos,"insert",letter), kw, kh, u, initial=(char == "q"))
            hbox:
                xalign .5 spacing gap
                use r36s_kb_key("", ToggleScreenVariable("upper"), kw, kh, u, ico="shift", kind="active" if upper else "function")
                for char in ("[]{}<>|" if symbols else "zxcvbnm"):
                    $ letter = char.upper() if upper else char
                    use r36s_kb_key(r36s_kb_escape(letter), r36s_kb_edit(target,value,pos,"insert",letter), kw, kh, u)
                use r36s_kb_key("", r36s_kb_edit(target,value,pos,"delete"), kw, kh, u, ico="delete", kind="function", focus_color="red")
            hbox:
                xalign .5 spacing gap
                use r36s_kb_key("ABC" if symbols else "?123", ToggleScreenVariable("symbols"), int(kw*1.3), kh, u, kind="function")
                use r36s_kb_key("", r36s_kb_edit(target,value,pos,"left"), kw, kh, u, ico="left", kind="function")
                use r36s_kb_key(r36s_t("Space"), r36s_kb_edit(target,value,pos,"insert"," "), kw*4, kh, u)
                use r36s_kb_key("", r36s_kb_edit(target,value,pos,"right"), kw, kh, u, ico="right", kind="function")
                if step == 2:
                    use r36s_kb_key("", r36s_kb_edit(target,value,pos,"insert","\n"), kw, kh, u, ico="enter", kind="function", focus_color="green")
        hbox:
            xalign .5 yalign 1.0 yoffset -gap spacing gap
            $ fw = int((w-24*u-2*gap)/3)
            use r36s_kb_key(r36s_t("Cancel"), Hide("r36s_editor"), fw, kh, u, ico="cancel", focus_color="red")
            if step == 2:
                use r36s_kb_key(r36s_t("Back"), SetScreenVariable("step",1), fw, kh, u, ico="left")
            if rename or step == 2:
                use r36s_kb_key(r36s_t("Rename" if rename else "Create"), Function(r36s_finish_editor,rename,full_name,content), fw, kh, u, ico="check", focus_color="green", enabled=valid)
            else:
                use r36s_kb_key(r36s_t("Next"), SetScreenVariable("step",2), fw, kh, u, ico="right", focus_color="green", enabled=valid)
        if r36s_files.message:
            text r36s_kb_escape(r36s_t(r36s_files.message)) size int(14*u) color "#aabbd0" substitute False xpos int(12*u) ypos int(h*.39)


init 991 python:
    def r36s_finish_editor(rename, name, content):
        ok = r36s_files.rename(name) if rename else r36s_files.create(name, content)
        if ok:
            renpy.hide_screen("r36s_editor")

screen r36s_file_restart():
    modal True
    zorder 1190
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action Hide("r36s_file_restart")

    key "r36s_menu" action [
        Hide("r36s_file_restart"),
        Hide("r36s_files")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.85)
        padding (ui_px(20), ui_px(20))

        vbox:
            spacing ui_px(12)

            text r36s_t('Deleted successfully.'):
                color "#ffffff"
                size ui_px(24)

            text r36s_t('Some changes may require restarting the game.'):
                color "#aabbd0"
                size ui_px(20)

            textbutton r36s_t('Continue playing'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action [
                    Hide("r36s_file_restart"),
                    Hide("r36s_files")
                ]

            textbutton r36s_t('Restart game'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_file_restart"),
                    Hide("r36s_files"),
                    Function(renpy.full_restart)
                ]


screen r36s_folder_actions():
    modal True
    zorder 1170
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action Hide("r36s_folder_actions")

    key "r36s_menu" action [
        Hide("r36s_folder_actions"),
        Hide("r36s_files")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.85)
        padding (ui_px(16), ui_px(16))

        vbox:
            spacing ui_px(8)

            text _r36s_os.path.basename(
                r36s_files.selected or ""
            ).replace("{", "{{"):
                color "#ffffff"
                size ui_px(24)
                substitute False

            textbutton r36s_t('Open folder'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action [
                    Hide("r36s_folder_actions"),
                    Function(r36s_files.open_selected_folder)
                ]

            textbutton r36s_t('Rename folder'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_folder_actions"),
                    Show("r36s_editor", rename=True)
                ]

            textbutton r36s_t('Delete folder'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_folder_actions"),
                    Show("r36s_folder_delete")
                ]

            textbutton r36s_t('Cancel'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action Hide("r36s_folder_actions")


screen r36s_folder_delete():
    modal True
    zorder 1180
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action Hide("r36s_folder_delete")

    key "r36s_menu" action [
        Hide("r36s_folder_delete"),
        Hide("r36s_files")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.85)
        padding (ui_px(16), ui_px(16))

        vbox:
            spacing ui_px(10)

            text r36s_t('Delete this folder?'):
                color "#ffffff"
                size ui_px(24)

            text _r36s_os.path.basename(
                r36s_files.selected or ""
            ).replace("{", "{{"):
                color "#ff9999"
                size ui_px(22)
                substitute False

            text r36s_t('Only empty folders can be deleted. Save your game first.'):
                color "#aabbd0"
                size ui_px(18)

            textbutton r36s_t('Cancel'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action Hide("r36s_folder_delete")

            textbutton r36s_t('Delete permanently'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_folder_delete"),
                    Function(r36s_files.delete_folder)
                ]
