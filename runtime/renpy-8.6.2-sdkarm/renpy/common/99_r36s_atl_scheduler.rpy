init 1650 python:

    def r36s_install_atl_scheduler():
        cls = renpy.display.transform.ATLTransform

        if getattr(cls, "_r36s_scheduler_installed", False):
            return

        original = cls.execute

        def scheduled_execute(self, *args, **kwargs):
            delay = original(self, *args, **kwargs)

            if delay is None:
                return None

            if renpy.get_screen("r36s_port_menu") is not None:
                minimum = 0.100
            else:
                minimum = 1.0 / 30.0

            return max(delay, minimum)

        cls.execute = scheduled_execute
        cls._r36s_scheduler_installed = True

    config.start_callbacks.append(r36s_install_atl_scheduler)
