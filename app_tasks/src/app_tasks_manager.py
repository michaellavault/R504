import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import sys
import logging, logging.config, yaml
import PyQt5.QtWidgets
import views.app

# Configuration de la journalisation
logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)

def main():
    with open('logging_config.yaml', 'rt') as f:
        conf = yaml.safe_load(f.read())

    # Configure the logging module with the config file
    logging.config.dictConfig(conf)

    # Initialisation de l'appli graphique
    app = PyQt5.QtWidgets.QApplication(sys.argv)
    # Fenêtre principale
    window = views.app.MainWindow()
    window.resize(800, 600)
    window.show()

    app.exec()

if __name__=="__main__":
    main()
