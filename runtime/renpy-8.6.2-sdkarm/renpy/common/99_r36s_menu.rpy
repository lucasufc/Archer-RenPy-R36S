init 980 python:
    import os as _r36s_lang_os
    _r36s_lang_path = "/storage/renpy/config/ui-language"
    try:
        with open(_r36s_lang_path) as _r36s_lang_file:
            r36s_language = _r36s_lang_file.read().strip()
    except OSError:
        r36s_language = "en"
    r36s_translations = {'Resume game': 'Continuar', 'Virtual keyboard': 'Teclado virtual', 'Text size': 'Tamanho do texto', 'Game files': 'Arquivos do jogo', 'Quit game': 'Sair do jogo', 'Language': 'Idioma', 'Back': 'Voltar', 'Open': 'Abrir', 'Options': 'Opções', 'Exit': 'Sair', '+ New file': '+ Novo arquivo', 'Empty folder': 'Pasta vazia', 'Read text': 'Ler texto', 'Rename': 'Renomear', 'Delete': 'Excluir', 'Cancel': 'Cancelar', 'Permanently delete this file?': 'Excluir este arquivo permanentemente?', 'Make sure you have saved your game before deleting files.': 'Salve o jogo antes de excluir arquivos.', 'Delete permanently': 'Excluir permanentemente', 'Prev': 'Anterior', 'Next': 'Próximo', 'Deleted successfully.': 'Excluído com sucesso.', 'Some changes may require restarting the game.': 'Algumas mudanças exigem reiniciar o jogo.', 'Continue playing': 'Continuar jogando', 'Restart game': 'Reiniciar jogo', 'Open folder': 'Abrir pasta', 'Rename folder': 'Renomear pasta', 'Delete folder': 'Excluir pasta', 'Delete this folder?': 'Excluir esta pasta?', 'Only empty folders can be deleted. Save your game first.': 'Apenas pastas vazias podem ser excluídas. Salve o jogo.', 'New file': 'Novo arquivo', 'Filename': 'Nome do arquivo', 'Extension': 'Extensão', 'Content': 'Conteúdo', 'Create': 'Criar', 'Custom': 'Outra', 'None': 'Sem extensão', 'Space': 'Espaço', 'Close': 'Fechar', 'Enter': 'Confirmar', 'Shift': 'Maiúsculas', 'Del': 'Apagar', 'Edit': 'Editar', 'File created.': 'Arquivo criado.', 'File renamed.': 'Arquivo renomeado.', 'File deleted.': 'Arquivo excluído.', 'Folder deleted.': 'Pasta excluída.'}
    r36s_translations.update({
        "Select": "Selecionar",
        "File explorer": "Explorador de arquivos"
    })
    r36s_translations.update({
        "Are you sure you want to quit?": "Tem certeza de que deseja sair?",
        "Unsaved progress will be lost.": "O progresso não salvo será perdido."
    })
    r36s_translations.update({
        "Controls": "Controles",
        "Gamepad": "Controle",
        "Virtual mouse": "Mouse virtual",
        "Advance / Select": "Avancar / Selecionar",
        "Back / Game menu": "Voltar / Menu do jogo",
        "Alternative action": "Acao alternativa",
        "R36S menu": "Menu R36S",
        "Save screen": "Tela de salvamento",
        "Load screen": "Tela de carregamento",
        "Quick save": "Salvamento rapido",
        "Quick load": "Carregamento rapido",
        "Rollback": "Voltar dialogo",
        "Game menu": "Menu do jogo",
        "Navigation": "Navegacao",
        "Hold to skip": "Segurar para avancar",
        "Are you sure you want to restart?": "Deseja reiniciar o jogo?",
        "Screen unavailable in this game.": "Tela indisponivel neste jogo.",
        "Change page": "Trocar pagina",
        "Coming soon": "Em breve"
    })
    r36s_translations.update({
        "Ren'Py Tools": "Ferramentas Ren'Py"
    })

    r36s_translations.update({
        "Ren'Py Controls": "Controles Ren'Py"
    })

    r36s_translations.update({
        "Mouse": "Mouse"
    })

    def r36s_t(s):
        return r36s_translations.get(s, s) if r36s_language == "pt" else s
    def r36s_set_language(lang):
        global r36s_language
        with open(_r36s_lang_path + ".tmp", "w") as f:
            f.write(lang)
        _r36s_lang_os.replace(_r36s_lang_path + ".tmp", _r36s_lang_path)
        r36s_language = lang

init 999 python:
    config.pad_bindings["pad_y_press"] = ["r36s_menu"]

    config.underlay.insert(
        0,
        renpy.Keymap(
            r36s_menu=Show("r36s_port_menu")
        )
    )

style r36s_button:
    background Frame("r36s_assets/button_normal.png",6,6)
    hover_background Frame("r36s_assets/button_hover.png",6,6)
    insensitive_background Frame("r36s_assets/button_disabled.png",6,6)
    padding (12, 6)

style r36s_button_text:
    color "#ffffff"
    hover_color "#ffffff"
    size 22
    xalign 0.5
    yalign 0.5

screen r36s_port_menu():
    modal True
    zorder 1200

    key "game_menu" action Hide("r36s_port_menu")
    key "r36s_menu" action Hide("r36s_port_menu")
    key "button_alternate" action NullAction()

    $ w = config.screen_width
    $ h = config.screen_height
    $ u = min(w / 640.0, h / 480.0)
    $ px = lambda n, u=u: max(1, int(round(n * u)))
    $ mw = w
    $ rh = int((h - px(144)) / 8)

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        align (0.5, 0.5)
        xsize mw
        ysize h
        padding (px(16), px(8))

        vbox:
            spacing px(6)
            xfill True

            hbox:
                xalign 0.5
                spacing px(12)

                add "r36s_assets/icon_mascot.png":
                    xysize (px(32), px(32))
                    yalign 0.5

                text r36s_t("Ren'Py Tools"):
                    color "#ffffff"
                    size px(28)
                    yalign 0.5

                add "r36s_assets/icon_python.png":
                    xysize (px(32), px(32))
                    yalign 0.5

            for title, ico, act in [
                ("Resume game", "play", Hide("r36s_port_menu")),
                ("Virtual keyboard", "keyboard", [Hide("r36s_port_menu"), Show("r36s_keyboard")]),
                ("Text size", "text", [Hide("r36s_port_menu"), Show("r36s_display_settings")]),
                ("Game files", "folder", [Hide("r36s_port_menu"), Function(r36s_files.open)]),
                ("Controls", "controls", [Hide("r36s_port_menu"), Show("r36s_controls")]),
                ("Language", "language", [Hide("r36s_port_menu"), Show("r36s_language_menu")]),
                ("Restart game", "restart", [Hide("r36s_port_menu"), Show("r36s_restart_confirm")]),
                ("Quit game", "power", [Hide("r36s_port_menu"), Show("r36s_quit_confirm")])
            ]:
                button:
                    style "r36s_button"
                    padding (px(12), px(3))
                    xfill True
                    ysize rh
                    action act
                    default_focus (ico == "play")

                    hbox:
                        xalign 0.0
                        yalign 0.5
                        spacing px(12)

                        add ("r36s_assets/icon_" + ico + ".png"):
                            xysize (px(28), px(28))
                            yalign 0.5

                        text r36s_t(title):
                            size px(22)
                            color "#ffffff"
                            yalign 0.5
                            xalign 0.0

            add Solid("#303846"):
                xysize (mw-px(32), px(2))

            hbox:
                xalign 0.5
                spacing px(14)

                for letter, title in [("a", "Select"), ("b", "Back"), ("y", "Exit")]:
                    hbox:
                        spacing px(4)
                        add ("r36s_assets/button_" + letter + ".png"):
                            xysize (px(24), px(24))
                            yalign 0.5
                        text r36s_t(title):
                            size px(18)
                            color "#ffffff"
                            yalign 0.5


init 991 python:
    def r36s_game_kb_arrow(direction):
        pg = renpy.pygame
        k = pg.K_LEFT if direction < 0 else pg.K_RIGHT
        pg.event.post(pg.event.Event(pg.KEYDOWN, key=k, mod=0, unicode="", repeat=False))
        pg.event.post(pg.event.Event(pg.KEYUP, key=k, mod=0, repeat=False))

screen r36s_keyboard():
    modal False
    zorder 1300
    default uppercase = False
    default symbols = False
    $ w = config.screen_width
    $ h = config.screen_height
    $ u = min(w/640.0, h/480.0)
    $ gap = max(2, int(4*u))
    $ kw = int((w-24*u-9*gap)/10)
    $ kh = int(h*.080)
    timer 0.30 repeat True action Function(renpy.restart_interaction)
    key "game_menu" action Hide("r36s_keyboard")
    key "r36s_menu" action Hide("r36s_keyboard")
    frame:
        background Solid("#151922")
        xalign .5 yalign 1.0
        xfill True
        padding (int(12*u), gap)
        vbox:
            xalign .5 spacing gap
            frame:
                background Solid("#080b10")
                xsize int(w-24*u)
                ysize int(h*.10)
                padding (int(6*u), 0)
                text renpy.display.behavior.r36s_input_preview().replace("{", "{{"):
                    substitute False
                    size int(22*u)
                    color "#ffffff"
                    yalign .5
            for row in (["1234567890", "!@#$%&*()-", "_+=.,:;?/'"] if symbols else ["1234567890", "qwertyuiop", "asdfghjkl"]):
                hbox:
                    xalign .5 spacing gap
                    for char in row:
                        $ letter = char.upper() if uppercase else char
                        use r36s_kb_key(letter.replace("{", "{{"), _TouchKeyboardTextInput(letter), kw, kh, u, initial=(char == "q"))
            hbox:
                xalign .5 spacing gap
                use r36s_kb_key("", ToggleScreenVariable("uppercase"), kw, kh, u, ico="shift", kind="active" if uppercase else "function")
                for char in ("[]{}<>|" if symbols else "zxcvbnm"):
                    $ letter = char.upper() if uppercase else char
                    use r36s_kb_key(letter.replace("{", "{{"), _TouchKeyboardTextInput(letter), kw, kh, u)
                use r36s_kb_key("", _TouchKeyboardBackspace(), kw, kh, u, ico="delete", kind="function", focus_color="red")
            hbox:
                xalign .5 spacing gap
                use r36s_kb_key("ABC" if symbols else "?123", ToggleScreenVariable("symbols"), int(kw*1.3), kh, u, kind="function")
                use r36s_kb_key("", Function(r36s_game_kb_arrow,-1), kw, kh, u, ico="left", kind="function")
                use r36s_kb_key(r36s_t("Space"), _TouchKeyboardTextInput(" "), kw*4, kh, u)
                use r36s_kb_key("", Function(r36s_game_kb_arrow,1), kw, kh, u, ico="right", kind="function")
                use r36s_kb_key("", [Hide("r36s_keyboard"), _TouchKeyboardReturn()], kw, kh, u, ico="enter", kind="function", focus_color="green")
            hbox:
                xalign .5 spacing gap
                use r36s_kb_key(r36s_t("Close"), Hide("r36s_keyboard"), int(kw*3), kh, u, ico="cancel", kind="function", focus_color="red")


screen r36s_display_settings():
    modal True
    zorder 1200
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action [
        Hide("r36s_display_settings"),
        Show("r36s_port_menu")
    ]

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        xalign 0.5
        yalign 0.5
        xsize int(config.screen_width * 0.8)
        padding (ui_px(20), ui_px(20))

        vbox:
            spacing ui_px(8)
            xfill True

            text r36s_t('Text size'):
                color "#ffffff"
                size ui_px(28)
                xalign 0.5

            for scale in [1.0, 1.15, 1.25, 1.5]:
                textbutton ("%d%%" % int(scale * 100)):
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    text_style "r36s_button_text"
                    text_size ui_px(22)
                    xfill True
                    action Preference("font size", scale)

            textbutton r36s_t('Back'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [
                    Hide("r36s_display_settings"),
                    Show("r36s_port_menu")
                ]

screen r36s_language_menu():
    modal True
    zorder 1200
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))

    key "game_menu" action [Hide("r36s_language_menu"), Show("r36s_port_menu")]
    key "r36s_menu" action Hide("r36s_language_menu")
    add Solid("#000000bb")
    frame:
        background Solid("#151922")
        align (0.5, 0.5)
        xsize int(config.screen_width * .8)
        padding (ui_px(20), ui_px(20))
        vbox:
            spacing ui_px(10)
            text "Language / Idioma" size ui_px(28) color "#ffffff"
            for code, title in [("en", "English (US)"), ("pt", "Português (BR)")]:
                button:
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    xfill True
                    action Function(r36s_set_language, code)
                    hbox:
                        spacing ui_px(12)
                        add ("r36s_assets/flag_" + ("us" if code == "en" else "br") + ".png") xysize (ui_px(38), ui_px(26))
                        text (title + ("  *" if r36s_language == code else "")) color "#ffffff" size ui_px(22)
            textbutton r36s_t('Back'):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                action [Hide("r36s_language_menu"), Show("r36s_port_menu")]


screen r36s_quit_confirm():
    modal True
    zorder 1250
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action [Hide("r36s_quit_confirm"), Show("r36s_port_menu")]
    key "r36s_menu" action Hide("r36s_quit_confirm")
    key "button_alternate" action NullAction()

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        align (0.5, 0.5)
        xsize int(config.screen_width * .84)
        padding (ui_px(20), ui_px(20))

        vbox:
            spacing ui_px(14)
            xfill True

            hbox:
                xalign 0.5
                spacing ui_px(10)

                add "r36s_assets/icon_power.png":
                    xysize (ui_px(32), ui_px(32))
                    yalign 0.5

                text r36s_t("Quit game"):
                    size ui_px(28)
                    color "#ffffff"
                    yalign 0.5

            text r36s_t("Are you sure you want to quit?"):
                size ui_px(22)
                color "#ffffff"
                xalign 0.5
                text_align 0.5

            text r36s_t("Unsaved progress will be lost."):
                size ui_px(18)
                color "#aabbd0"
                xalign 0.5
                text_align 0.5

            textbutton r36s_t("Cancel"):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action [Hide("r36s_quit_confirm"), Show("r36s_port_menu")]

            textbutton r36s_t("Quit game"):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action Quit(confirm=False)

            add Solid("#303846"):
                xysize (int(config.screen_width * .84)-ui_px(40), ui_px(2))

            hbox:
                xalign 0.5
                spacing ui_px(14)

                for letter, title in [("a", "Select"), ("b", "Back"), ("y", "Exit")]:
                    hbox:
                        spacing ui_px(4)

                        add ("r36s_assets/button_" + letter + ".png"):
                            xysize (ui_px(24), ui_px(24))
                            yalign 0.5

                        text r36s_t(title):
                            size ui_px(18)
                            color "#ffffff"
                            yalign 0.5


screen r36s_controls():
    modal True
    zorder 1250
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 0.9
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    default page = 0

    key "game_menu" action [Hide("r36s_controls"), Show("r36s_port_menu")]
    key "r36s_menu" action Hide("r36s_controls")
    key "button_alternate" action NullAction()
    key "focus_left" action SetScreenVariable("page", 0)
    key "focus_right" action SetScreenVariable("page", 1)
    if page == 0:
        key "button_select" action SetScreenVariable("page", 1)
    else:
        key "button_select" action Show("r36s_mouse_settings")

    add Solid("#10141c")

    frame:
        background Solid("#151922")
        align (0.5, 0.5)
        xsize int(config.screen_width * .94)
        padding (ui_px(16), ui_px(12))

        vbox:
            spacing ui_px(3)
            xfill True

            hbox:
                spacing ui_px(10)
                add "r36s_assets/icon_controls.png" xysize (ui_px(32), ui_px(32))
                text r36s_t("Ren'Py Controls") size ui_px(28) color "#ffffff"

            hbox:
                xalign 0.5
                spacing ui_px(10)

                for index, title, ico in [
                    (0, "Gamepad", "icon_controls.png"),
                    (1, "Mouse", "icon_mouse.png")
                ]:
                    button:
                        style "r36s_button"
                        padding (ui_px(12), ui_px(4))
                        xsize int(config.screen_width * .40)
                        background Frame(
                            "r36s_assets/button_hover.png" if page == index else "r36s_assets/button_normal.png",
                            6, 6
                        )
                        hover_background Frame("r36s_assets/button_hover.png",6,6)
                        action SetScreenVariable("page",index)

                        hbox:
                            align (0.5,0.5)
                            spacing ui_px(8)

                            add ("r36s_assets/"+ico):
                                xysize (ui_px(26), ui_px(26))
                                yalign 0.5

                            text r36s_t(title):
                                color "#ffffff"
                                size ui_px(22)
                                yalign 0.5

            if page == 0:

                for btn, desc in [
                    ("A", "Advance / Select"),
                    ("B", "Back / Game menu"),
                    ("X", "Alternative action"),
                    ("Y", "Ren'Py Tools"),
                    ("R1", "Save screen"),
                    ("R2", "Quick save"),
                    ("L1", "Load screen"),
                    ("L2", "Quick load"),
                    ("SELECT", "Rollback"),
                    ("START", "Game menu"),
                    ("FN", "Hold to skip"),
                    ("D-PAD", "Navigation")
                ]:
                    hbox:
                        spacing ui_px(12)

                        frame:
                            background Frame("r36s_assets/button_normal.png",6,6)
                            xsize ui_px(90)
                            ysize ui_px(24)
                            padding (ui_px(0), ui_px(0))

                            if btn in ("A","B","X","Y"):
                                add ("r36s_assets/button_"+btn.lower()+".png"):
                                    xysize (ui_px(24), ui_px(24))
                                    align (0.5,0.5)
                            else:
                                text btn:
                                    size ui_px(18)
                                    color "#ffffff"
                                    align (0.5,0.5)

                        text r36s_t(desc):
                            size ui_px(19)
                            color "#ffffff"
                            yalign 0.5

            else:

                null height ui_px(8)

                for btn, desc in [
                    ("L-STICK", "Move cursor"),
                    ("A", "Left click / Drag"),
                    ("B", "Right click"),
                    ("D-PAD", "Hide cursor")
                ]:
                    hbox:
                        spacing ui_px(12)

                        frame:
                            background Frame("r36s_assets/button_normal.png",6,6)
                            xsize ui_px(100)
                            ysize ui_px(30)
                            padding (ui_px(0), ui_px(0))

                            text btn:
                                size ui_px(18)
                                color "#ffffff"
                                align (0.5,0.5)

                        text r36s_mouse_t(desc):
                            size ui_px(20)
                            color "#ffffff"
                            yalign 0.5

                null height ui_px(12)

                textbutton r36s_mouse_t("Mouse Settings"):
                    style "r36s_button"
                    padding (ui_px(12), ui_px(4))
                    text_style "r36s_button_text"
                    text_size ui_px(22)
                    xfill True
                    action Show("r36s_mouse_settings")

                null height ui_px(8)

            add Solid("#303846"):
                xysize (int(config.screen_width*.94)-ui_px(32), ui_px(2))

            hbox:
                xalign 0.5
                spacing ui_px(12)

                for letter, desc in [("a","Change page" if page == 0 else "Select"),("b","Back"),("y","Exit")]:
                    hbox:
                        spacing ui_px(4)
                        add ("r36s_assets/button_"+letter+".png") xysize (ui_px(24), ui_px(24))
                        text r36s_t(desc) size ui_px(17) color "#ffffff"


screen r36s_restart_confirm():
    modal True
    zorder 1250
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    key "game_menu" action [Hide("r36s_restart_confirm"), Show("r36s_port_menu")]
    key "r36s_menu" action Hide("r36s_restart_confirm")
    key "button_alternate" action NullAction()

    add Solid("#000000bb")

    frame:
        background Solid("#151922")
        align (0.5, 0.5)
        xsize int(config.screen_width * .84)
        padding (ui_px(20), ui_px(20))

        vbox:
            spacing ui_px(14)
            xfill True

            hbox:
                xalign 0.5
                spacing ui_px(10)

                add "r36s_assets/icon_restart.png":
                    xysize (ui_px(32), ui_px(32))
                    yalign 0.5

                text r36s_t("Restart game"):
                    size ui_px(28)
                    color "#ffffff"
                    yalign 0.5

            text r36s_t("Are you sure you want to restart?"):
                size ui_px(22)
                color "#ffffff"
                xalign 0.5
                text_align 0.5

            text r36s_t("Unsaved progress will be lost."):
                size ui_px(18)
                color "#aabbd0"
                xalign 0.5
                text_align 0.5

            textbutton r36s_t("Cancel"):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                default_focus True
                action [Hide("r36s_restart_confirm"), Show("r36s_port_menu")]

            textbutton r36s_t("Restart game"):
                style "r36s_button"
                padding (ui_px(12), ui_px(4))
                text_style "r36s_button_text"
                text_size ui_px(22)
                xfill True
                action [Hide("r36s_restart_confirm"), Function(renpy.full_restart)]

            add Solid("#303846"):
                xysize (int(config.screen_width * .84)-ui_px(40), ui_px(2))

            hbox:
                xalign 0.5
                spacing ui_px(14)

                for letter, title in [("a", "Select"), ("b", "Back"), ("y", "Exit")]:
                    hbox:
                        spacing ui_px(4)

                        add ("r36s_assets/button_" + letter + ".png"):
                            xysize (ui_px(24), ui_px(24))
                            yalign 0.5

                        text r36s_t(title):
                            size ui_px(18)
                            color "#ffffff"
                            yalign 0.5




init 1100 python:
    from renpy.display import r36s_mouse

    r36s_mouse_translations = {
        "Mouse Settings": "Config. do mouse",
        "Sensitivity": "Sensibilidade",
        "Cursor size": "Tamanho do cursor",
        "Auto-hide cursor": "Ocultar cursor",
        "Restore defaults": "Restaurar padrao",
        "Slow": "Lenta",
        "Normal": "Normal",
        "Fast": "Rapida",
        "Turbo": "Turbo",
        "Small": "Pequeno",
        "Medium": "Medio",
        "Large": "Grande",
        "Never": "Nunca",
        "Move cursor": "Mover cursor",
        "Left click / Drag": "Clique esq. / Arrastar",
        "Right click": "Clique direito",
        "Hide cursor": "Ocultar cursor",
        "Settings saved automatically": "Configuracoes salvas automaticamente",
        "Could not save settings": "Erro ao salvar configuracoes",
        "Adjust": "Ajustar"
    }

    def r36s_mouse_t(value):
        if r36s_language == "pt":
            return r36s_mouse_translations.get(value, value)
        return value

    def r36s_mouse_label(key):
        value = r36s_mouse.settings[key]

        if key == "sensitivity":
            labels = {
                0.6: "Slow",
                1.0: "Normal",
                1.4: "Fast",
                2.0: "Turbo"
            }

            return r36s_mouse_t(labels[value]) + " (" + str(int(round(value*100))) + "%)"

        if key == "size":
            return r36s_mouse_t({
                1.0: "Small",
                1.35: "Medium",
                1.7: "Large"
            }[value])

        if value == 0:
            return r36s_mouse_t("Never")

        return str(value) + "s"


screen r36s_mouse_settings():
    modal True
    zorder 1300
    $ ui_scale = min(config.screen_width / 640.0, config.screen_height / 480.0) * 1.0
    $ ui_px = lambda n, k=ui_scale: int(round(n * k))


    default selected = 0

    $ fields = ["sensitivity", "size", "timeout"]
    $ labels = ["Sensitivity", "Cursor size", "Auto-hide cursor"]
    $ mw = int(config.screen_width * .94)
    $ preview_size = max(18, int(config.screen_width * .035 * r36s_mouse.settings["size"]))

    key "game_menu" action Hide("r36s_mouse_settings")
    key "r36s_menu" action [Hide("r36s_mouse_settings"), Hide("r36s_controls")]
    key "button_alternate" action NullAction()

    key "focus_up" action SetScreenVariable("selected", (selected-1)%4)
    key "focus_down" action SetScreenVariable("selected", (selected+1)%4)

    if selected < 3:
        key "focus_left" action Function(r36s_mouse.cycle_setting, fields[selected], -1)
        key "focus_right" action Function(r36s_mouse.cycle_setting, fields[selected], 1)
        key "button_select" action Function(r36s_mouse.cycle_setting, fields[selected], 1)
    else:
        key "button_select" action Function(r36s_mouse.reset_settings)

    add Solid("#10141c")

    frame:
        background Solid("#151922")
        align (0.5,0.5)
        xsize mw
        padding (ui_px(16), ui_px(12))

        vbox:
            spacing ui_px(8)
            xfill True

            hbox:
                spacing ui_px(10)

                add "r36s_assets/icon_mouse.png":
                    xysize (ui_px(32), ui_px(32))

                text r36s_mouse_t("Mouse Settings"):
                    size ui_px(28)
                    color "#ffffff"
                    yalign 0.5

            add Solid("#303846"):
                xysize (mw-ui_px(32), ui_px(2))

            for i in range(3):
                frame:
                    background Frame("r36s_assets/button_hover.png" if selected == i else "r36s_assets/button_normal.png",6,6)
                    xfill True
                    ysize int(config.screen_height*.10)
                    padding (ui_px(10), ui_px(4))

                    fixed:
                        text r36s_mouse_t(labels[i]):
                            size ui_px(21)
                            color "#ffffff"
                            align (0.0,0.5)

                        text ("<  " + r36s_mouse_label(fields[i]) + "  >"):
                            size ui_px(20)
                            color "#ffffff"
                            align (1.0,0.5)

            frame:
                background Solid("#202632")
                xfill True
                ysize int(config.screen_height*.14)

                add "r36s_assets/cursor.png":
                    xysize (preview_size,preview_size)
                    align (0.5,0.5)

            frame:
                background Frame("r36s_assets/button_hover.png" if selected == 3 else "r36s_assets/button_normal.png",6,6)
                xfill True
                ysize int(config.screen_height*.09)

                text r36s_mouse_t("Restore defaults"):
                    size ui_px(21)
                    color "#ffffff"
                    align (0.5,0.5)

            text r36s_mouse_t("Could not save settings" if r36s_mouse.settings_error else "Settings saved automatically"):
                size ui_px(16)
                color "#aabbd0"
                xalign 0.5

            add Solid("#303846"):
                xysize (mw-ui_px(32), ui_px(2))

            hbox:
                xalign 0.5
                spacing ui_px(14)

                for letter, desc in [("a","Select"),("b","Back"),("y","Exit")]:
                    hbox:
                        spacing ui_px(4)
                        add ("r36s_assets/button_"+letter+".png") xysize (ui_px(24), ui_px(24))
                        text r36s_t(desc) size ui_px(18) color "#ffffff"
