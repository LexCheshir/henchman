import threading
import time

import pynput


class Clicker:
    def __init__(self, button="left", interval=0.1):
        self.button = self._get_button(button)
        self.interval = interval
        self.active = False
        self.listener = None
        self.click_thread = None

    def _get_button(self, button_name):
        if button_name.lower() == "left":
            return pynput.mouse.Button.left
        elif button_name.lower() == "right":
            return pynput.mouse.Button.right
        else:
            raise ValueError("Button must be 'left' or 'right'")

    def _clicker(self):
        mouse = pynput.mouse.Controller()
        while self.active:
            mouse.click(self.button)
            time.sleep(self.interval)

    def _dota_accept(self):
        mouse = pynput.mouse.Controller()
        range: int = 200
        interval = 1
        while self.active:
            mouse.click(self.button)
            mouse.move(0, range)
            time.sleep(interval)
            mouse.click(self.button)
            mouse.move(0, -range)
            time.sleep(interval)

    def start(self, key) -> bool:
        if not self.active and key == pynput.keyboard.Key.f9:
            print("Started")
            self.active = True
            self.click_thread = threading.Thread(target=self._clicker)
            self.click_thread.start()
        return True

    def stop(self, key) -> bool:
        if self.active and key == pynput.keyboard.Key.f10:
            print("Stopped")
            self.active = False
            self.click_thread.join()
        return True


def main():
    clicker = Clicker(
        button="left",
        interval=0.01,
    )
    with pynput.keyboard.Listener(
        on_press=clicker.start,
        on_release=clicker.stop,
    ) as listener:
        listener.join()


if __name__ == "__main__":
    print("Ello there")
    main()
