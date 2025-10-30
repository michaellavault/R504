import datetime
import logging
import PyQt5, PyQt5.QtCore

logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)

import tasks.task



class TaskView(tasks.task.Task,
               PyQt5.QtWidgets.QListWidgetItem
               ):
    """Classe décrivant la représentation graphique/vue d'une tâche
    en s'appuyant (par héritage) :

    * sur un composant graphique de type `PyQt5.QtWidgets.QListWidgetItem`
      (représentant un élément d'une liste de widgets)

    .. seealso:: Modèle d'une tache (:py:obj:`tasks.task.Task`)
    """

    def __init__(self, description,
                 state=False,
                 date=None):
        """Initialise le composant graphique

        :param description: La description à afficher
        :param state: L'état de la tâche (cochée si *fait*, non cochée sinon)
                      (par défaut :py:obj:`False`)
        :param date: La date à afficher  (par défaut :py:obj:`None`)

        .. seealso:: Modèle d'une tache (:py:obj:`tasks.task.Task`)

        .. todo:: En attendant du code de :py:obj:`tasks.task.Task`
        """
        try:
            tasks.task.Task.__init__(self, description,
                                     state=state,
                                     date=date) # construit la tache
        except:
            tasks.task.Task.__init__(self, description, state=state)
            self.date = "??/??/????"

        try:
            description = self.description
            state = self.state
            date = self.date
        except:
            LOGGER.warning("Constructeur de Task non finalisé")


        PyQt5.QtWidgets.QListWidgetItem.__init__(self,
                                                 self.date + " - " + description)

        # Ajoute la vue d'une zone à cocher/décocher pour l'élément
        self.setFlags(self.flags() | PyQt5.QtCore.Qt.ItemFlag.ItemIsUserCheckable)

        # Adapte la vue de la tache à son état
        self.__adapt_check_to_state()
        self.__adapt_font_to_state()

    def __adapt_check_to_state(self):
        """Adapte la représentation graphique de la coche (cochée ou non) à
        l'état de la tâche (*fait* ou *à faire*).

        .. seealso:: Attribut _state_ du modèle d'une tache (:py:obj:`tasks.task.Task`)

        .. todo:: En attendant du code de :py:obj:`tasks.task.Task`
        """
        try:
            if self.state:
                self.setCheckState(PyQt5.QtCore.Qt.CheckState.Checked)
            else:
                self.setCheckState(PyQt5.QtCore.Qt.CheckState.Unchecked)
        except:
            LOGGER.warning("Propriété task.state non finalisée")

    def __adapt_font_to_state(self):
        """Adapte la police (rayée ou non) à l'état de la tâche
        (*fait* ou *à faire*).

        .. seealso:: Attribut _state_ du modèle d'une tache (:py:obj:`tasks.task.Task`)
        """
        try:
            font = self.font()
            if self.state == True:
                font.setStrikeOut(True)
            else:
                font.setStrikeOut(False)
            self.setFont(font)
        except:
            LOGGER.warning("Propriété task.state non finalisée")

    def change_state_view(self):
        """Change l'état de la tâche et de la vue qui la représente, en
        modifiant la coche et les raillures de la police.

        .. seealso:: :py:func:`tasks.task.Task.change_state`
        """
        try:
            self.change_state() # Appel de la méthode change_state héritée de tasks.task.Task
            self.__adapt_check_to_state()
            self.__adapt_font_to_state()
        except:
            LOGGER.warning(f"Méthode task.change_state() non finalisée")

    def change_description(self, new_description):
        """
        Change la description d'une tâche pour `new_description` à condition que
        la tâche n'est pas été déjà *faite*.

        Sinon, affiche une alerte de type :py:class:`PyQt5.QtWidgets.QMessageBox`

        :param new_description: La nouvelle description de la tâche

        .. seealso:: Propriété _description_ du modèle d'une tache
                     (:py:obj:`tasks.task.Task`)
        """
        try:
            self.description = new_description
            self.setText(self.date + " - " + self.description)
        except:
            PyQt5.QtWidgets.QMessageBox.warning(None,
                                                "Attention",
                                                "Modification impossible, la tâche ayant déjà été faite")

