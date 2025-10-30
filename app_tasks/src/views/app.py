import logging
import PyQt5, PyQt5.QtCore, PyQt5.QtWidgets

import views.tasks_list
import views.task

logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)


try:
    import tasks.tasks_list
except Exception as e:
    LOGGER.debug("Module tasks.tasks_list manquant")


class MainWindow(PyQt5.QtWidgets.QMainWindow):
    """
    Classe initialisant la fenêtre (principale) de l'application `app_tasks_manager`.
    """

    def __init__(self):
        """Constructeur de la fenêtre principale de l'application,
        ayant pour attributs principaux :

        * tasks_list_view (public) : composant graphique présentant une liste
          de vue, chacune affichant une tâche, et basé sur la
          classe :py:class:`views.tasks_list.TasksListView`
        * saisie (public) : composant graphique permettant la saisie du descriptif d'une tâche,
          et basé sur la classe :py:class:`PyQt5.QtWidgets.QLineEdit`
        """
        super().__init__()  # Appel au constructeur de QtWidgets.QMainWindow

        self.setWindowTitle("Gestionnaire de tâches")  # Titre de la fênetre

        self.__init_menu()
        self.__init_statut()
        self.__init_zone_centrale()

    def __init_menu(self):
        """Initialise les éléments de la barre de menu (avec ses menus `Fichier`, `Tâches`)"""
        barre_menu = self.menuBar()  # Récupération de la barre de menu par défaut

        # Le menu Fichier et ses actions (Ouvrir, Sauvegarder)
        menu_fichier = PyQt5.QtWidgets.QMenu("Fichier",
                                             self)  # Déclaration du menu Fichier
        barre_menu.addMenu(
            menu_fichier)  # Ajout du menu Fichier à la barre de menu

        open_fichier = PyQt5.QtWidgets.QAction("Ouvrir",
                                               self)  # Déclaration de l'action Fichier > Ouvrir
        menu_fichier.addAction(
            open_fichier)  # Ajout de l'action Fichier > Ouvrir à Fichier

        open_fichier.triggered.connect(
            self.get_tasks_from_file)  # Déclaration de la callback sur Fichier > Ouvrir
        save_fichier = PyQt5.QtWidgets.QAction("Sauvegarder",
                                               self)  # Idem pour l'action Fichier > Sauvegarder
        menu_fichier.addAction(save_fichier)
        save_fichier.triggered.connect(self.save_tasks_to_file)

        # L'entrée Taches
        menu_taches = PyQt5.QtWidgets.QMenu("Taches",
                                            self)  # Déclaration du menu Taches
        barre_menu.addMenu(
            menu_taches)  # Ajout du menu Taches à la barre de menu
        purge_taches = PyQt5.QtWidgets.QAction("Purger les tâches faites",
                                               self)  # Ajout de l'action Taches > Purger les tâches faites
        menu_taches.addAction(purge_taches)
        purge_taches.triggered.connect(self.remove_done_tasks)

        # L'entrée BDD
        menu_bdd = PyQt5.QtWidgets.QMenu("BDD",
                                         self)  # Déclaration du menu BDD
        barre_menu.addMenu(menu_bdd)  # Ajout du menu Taches à la barre de menu
        import_bdd = PyQt5.QtWidgets.QAction("Importer les taches de la BDD",
                                             self)  # Idem pour l'action Fichier > Sauvegarder
        menu_bdd.addAction(import_bdd)
        import_bdd.triggered.connect(self.get_tasks_from_bdd)

    def __init_statut(self):
        """Initialise les éléments du statut"""
        statut = self.statusBar()  # récupération de la barre de statut
        statut.addWidget(PyQt5.QtWidgets.QLabel("© Michael Jackson , 2024"))

    def __init_zone_centrale(self):
        """Initialise les composants de la zone centrale de la fenêtre
        dont l'attribut `tasks_list_view`"""

        # Le composant graphique central avec son layout
        # **********************************************
        widget_central = PyQt5.QtWidgets.QWidget()  # Déclaration du composant graphique central de la fenêtre
        self.setCentralWidget(
            widget_central)  # Ajout du composant central à la fenêtre
        layout_widget = PyQt5.QtWidgets.QVBoxLayout()  # Déclaration d'un layout vertical
        widget_central.setLayout(
            layout_widget)  # Donne au composant central son layout

        # La liste des tâches
        # ******************************
        self.tasks_list_view = views.tasks_list.TasksListView()  # Instanciation d'un objet TasksListView
        self.tasks_list_view.setMinimumSize(500, 200)  # Taille préférée
        layout_widget.addWidget(
            self.tasks_list_view)  # Ajout au composant graphique central

        # Les boutons
        # ***********
        layout_zoneBoutons = PyQt5.QtWidgets.QHBoxLayout()  # Déclaration d'un layout horizontal pour les boutons
        layout_widget.addLayout(
            layout_zoneBoutons)  # Ajout au composant graphique central

        self.saisie = PyQt5.QtWidgets.QLineEdit(
            "")  # Déclaration d'un composant de type "Saisie textuelle"
        self.saisie.setPlaceholderText(
            "Saisir une nouvelle tâche")  # Fixe le texte d'invit de saisie
        # self.saisie.returnPressed.connect(self.keyPressEvent)
        # self.saisie.keyPressEvent = self.keyPressEvent
        layout_zoneBoutons.addWidget(
            self.saisie)  # Ajout au layout horizontal pour les boutons

        bouton = PyQt5.QtWidgets.QPushButton(
            "Ajouter")  # Déclaration d'un bouton
        layout_zoneBoutons.addWidget(bouton)  # Ajout au layout
        bouton.clicked.connect(
            self.add_new_task)  # Déclaration de la callback s'exécutant en cas de click sur bouton

    def get_tasks_from_file(self):
        """Callback déclenchée après clic sur le menu `Fichier` > `Ouvrir` :

        * ouvre une boite de dialogue permettant de sélectionner un fichier (contenant une liste de tâches au format JSON)

        .. seealso:: py:func:`tasks.tasks_list.get_from_file`

        .. todo:: en attente du code de py:func:`tasks.tasks_list.get_from_file`

        """
        # Créé une boite de dialogue
        boite_dialogue = PyQt5.QtWidgets.QFileDialog(self)
        boite_dialogue.setFileMode(
            PyQt5.QtWidgets.QFileDialog.FileMode.ExistingFiles)
        boite_dialogue.setViewMode(PyQt5.QtWidgets.QFileDialog.ViewMode.List)
        if boite_dialogue.exec():  # lance l'exécution de la fenêtre de choix de fichier
            fichiers_selectionnes = boite_dialogue.selectedFiles()  # la liste des fichiers choisis
            if fichiers_selectionnes:
                fichier = fichiers_selectionnes[
                    0]  # On ne considère que le premier

                try:
                    liste_taches = tasks.tasks_list.get_from_file(
                        fichier)  # Charge la liste des taches
                    self.tasks_list_view.clear()
                    for tache in liste_taches:
                        self.tasks_list_view.add_task(tache.description,
                                                      tache.state,
                                                      tache.date)
                except:
                    LOGGER.warning(
                        f"Méthode tasks.tasks_list.get_from_file non fonctionnelle")

        else:
            LOGGER.debug(f"Action annulée")

    def get_tasks_from_bdd(self):
        """Callback déclenchée après clic sur le menu `BDD` > `Import`
        pour déclencher le téléchargement des tâches depuis une BDD.
        """
        try:
            liste_taches = []
            tasks.tasks_list.from_bdd(liste_taches)
            # self.tasks_list_view.clear()
            for tache in liste_taches:
                self.tasks_list_view.add_task(tache.description,
                                              tache.state,
                                              tache.date)
        except:
            LOGGER.warning(
                f"Méthode tasks.tasks_list.from_bdd non fonctionnelle")

    def save_tasks_to_file(self):
        """Callback déclenchée après clic sur le menu `Fichier` > `Sauvegarder`
        pour enregistrer les tâches de `tasks_list_view` dans le fichier
        `"agenda.json"` (du répertoire courant)
        """
        self.tasks_list_view.save_tasks_to_file()

    def remove_done_tasks(self):
        """Callback déclenchée après clic sur le menu `Taches` > `Purger les tâches faites`
        """
        self.tasks_list_view.remove_done_tasks()

    def add_new_task(self):
        """Callback déclenchée par un clic sur le bouton `Ajouter` pour
        ajouter une tâche dont le descriptif est saisi dans le composant
        graphique `saisie` puis rafraichir la zone de saisie
        """
        descriptif = self.saisie.text()  # Récupère le contenu textuel de la zone de saisie
        if descriptif:
            try:
                self.tasks_list_view.add_task(descriptif)
                self.saisie.setText("")
            except:
                # PyQt5.QtWidgets.QMessageBox.warning(None,
                #                                    "Attention",
                #                                    "Ajout impossible")
                self.saisie.setText("")

    def keyPressEvent(self, e):
        """Callback déclenchée par l'appuie sur la touche Enter dans la
        zone de saisie du texte"""
        if e.key() == PyQt5.QtCore.Qt.Key_Return:
            self.add_new_task()
        else:
            super().keyPressEvent(e)
