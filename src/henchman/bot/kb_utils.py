import threading
import time

import pynput


class Clicker:
    def __init__(self, button="left", interval=0.1):
        self.button = self._get_button(button)
        self.interval = interval
        self.clicking = False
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
        while self.clicking:
            mouse.click(self.button)
            time.sleep(self.interval)

    def start(self, key) -> bool:
        if not self.clicking and key == pynput.keyboard.Key.f10:
            self.clicking = True
            self.click_thread = threading.Thread(target=self._clicker)
            self.click_thread.start()
        return True

    def stop(self, key) -> bool:
        if self.clicking and key == pynput.keyboard.Key.f11:
            self.clicking = False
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
