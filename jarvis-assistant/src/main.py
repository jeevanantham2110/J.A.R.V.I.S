from assistant.core import JarvisAssistant
from gui.interface import JarvisGUI

def main():
    assistant = JarvisAssistant()
    gui = JarvisGUI(assistant)
    gui.run()

if __name__ == "__main__":
    main()