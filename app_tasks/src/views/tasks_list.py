

import logging
import PyQt5, PyQt5.QtCore, PyQt5.QtWidgets
import tasks
import views.task

logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)


class IterTasksListView:
    """Classe définissant un itérateur pour un objet de type :py:class:`views.tasks_list.TasksListView`
    """

    def __init__(self, task_list_view):
        """Initialisation"""
        self.i = 0 # indice initial de l'élément exploré
        self.task_list_view = task_list_view  # Objet exploré

    def __iter__(self):
        """Méthode spéciale imposée pour l'itération"""
        return self

    def __next__(self):
        """Retourne l'élément d'indice self.i et passe à l'élément suivant en vue
        de la prochaine itération"""
        if self.i < self.task_list_view.count():
            element = self.task_list_view.item(self.i)
            self.i += 1
            return element
        else:
            # si cet élément n'existe pas, lève une exception
            raise StopIteration



class TasksListView(PyQt5.QtWidgets.QListWidget):
    """Classe décrivant la représentation graphique d'une liste de widgets
    :py:class:`PyQt5.QtWidgets.QListWidget`, chacun représentant
    une tâche (:py:class:`tasks.task.Task`).

    En héritant de :py:class:`PyQt5.QtWidgets.QListWidget`, elle dispose de
    toutes les méthodes de la classe mère.

    .. seealso:: :py:mod:`tasks.task_list`
    """

    def __init__(self):
        """Initialisation de la liste de widgets, avec ajout de 4 tâches
        fictives, et mise en place des évènements *clic simple sur une tâche*
        et *clic double sur une tâche* avec *callbacks* associés.
        """
        PyQt5.QtWidgets.QListWidget.__init__(self)

        # Initialisation des taches de la liste des tâches
        # **************************************************************

        # Instancie la vue d'une tache
        item = views.task.TaskView(
            "Code de tasks.task.Task à finir",
            state=False)
        try:
            item.description  = "Code de tasks.task.Task OK"
            item.state
            item = views.task.TaskView("Code basique de tasks.task.Task OK", state=True)
        except:
            pass
        self.append(item)

        try:
            item.date
            item2 = views.task.TaskView("Gestion des dates de tasks.task.Task OK", state=True) # OK", state=True)
        except:
            item2 = views.task.TaskView("Gestion des dates de tasks.task.Task à finir", state=False)
        self.append(item2)

        # Déclaration des callbacks
        # *************************
        self.itemDoubleClicked.connect(self.change_widget_description)
        self.itemClicked.connect(self.change_widget_state_view) # en cas de (simple) clic sur une tâche

    def change_widget_state_view(self, widget):
        """Après clic (simple) sur un `widget` de la liste (représentant une tâche),
        déclenche le changement d'état de la tâche.

        :param widget: L'objet widget (de type :py:class:`views.task.TaskView`) sur lequel le clic a eu lieu
        """
        widget.change_state_view()

    def add_task(self, description, state=False, date=None):
        """Créé un widget représentant une tâche de `description` donnée et
        l'ajout au composante graphique représentant la liste des tâches

        :param description: La description de la nouvelle tache
        :param state: L'état de la nouvelle tâche (par défaut :py:obj:`False`)
        :param date: La date de la nouvelle tâche (par défaut :py:obj:`None`)
        
        .. seealso:: :py:func:`tasks.tasks_list.add_task`
        """
        item = views.task.TaskView(description, state=state, date=date) # Instancie la vue d'une tache
        try:
            tasks.tasks_list.add_task(item, self)  # Ajout d'une tache à la listeView
        except ValueError as e:
            PyQt5.QtWidgets.QMessageBox.warning(None,
                                                "Attention",
                                                "Ajout impossible, la tâche existant déjà")
        except:
            LOGGER.warning(
                "Méthode tasks.tasks_list.add_task non fonctionnelle")



    def is_in(self, search_description):
        """Teste si la liste des widgets contient déjà une tâche (de description donnée par `search_description`,
        peu importe son état ou sa date).

        :param search_description: Le descriptif recherché
        :return: :py:obj:`True` ou :py:obj:`False`
        """
        for i in range(self.count()):  # la liste
            tache = self.item(i)  # l'item i
            if tache.description == search_description:
                return True
        return False

    def append(self, item):
        """Redéfinit la méthode `append` d'ajout d'un item à une liste pour
        rétrocompatibilité avec
        la gestion des listes de taches de :py:mod:`tasks.task_list`

        :param item: le widget à ajouter à l'objet `TasksListView`
        """
        self.addItem(item)


    def change_widget_description(self, widget):
        """Après clic double sur un `widget`,
        permet de changer le descriptif d'une tache (et de mettre à jour son rendu visuel) en
        déclenchant l'apparition d'une fenêtre de saisie (:py:class:`PyQt5.QtWidgets.QInputDialog.getText`)
        pour choisir le nouveau descriptif.

        Si le descriptif saisi ne correspond pas à celui d'une autre tâche de la liste, la tache est mise à jour.

        Sinon, la tache est inchangée et une alerte est affichée (:py:class:`PyQt5.QtWidgets.QMessageBox`).

        Le changement de descriptif ne peut être fait que sur une tache d'état *non fait*.

        :param: L'objet `widget` (de type :py:class:`views.task.TaskView`) sur lequel a lieu le clic

        .. todo:: Adaptez les modifications de la tâche au modèle.
        """
        widget.change_state_view() # Annule le changement d'état
        text, ok = PyQt5.QtWidgets.QInputDialog.getText(None,
                                                        f"Modifie \"{widget.description}\"",
                                                        'Nouveau descriptif')
        if ok and text:
            if text != widget.description: # si la description a changé
                # La tache existe-t-elle déjà ?
                if not self.is_in(text):
                    widget.change_description(text)
                else:
                    PyQt5.QtWidgets.QMessageBox.warning(None,
                                                        "Attention",
                                                        "Modification impossible, la tâche existant déjà")


    def remove_done_tasks(self):
        """Après clic sur le menu `Fichier` > `Purge`, déclenche la suppression
        des taches *faites*.
        
        .. seealso:: :py:mod:`tasks.tasks_list`
        """
        for i in range(self.count()-1, -1, -1):
            tache = self.item(i) # l'item i
            try:
                if tache.state:
                    self.takeItem(i)
            except:
                pass

    def save_tasks_to_file(self, fichier="agenda.json"):
        """Sauvegarde la liste des tâches dans un fichier avec leur représentation JSON 
        (par défaut `agenda.json`)
        
        :param fichier: Le fichier de sauvegarde 
        
        .. seealso:: :py:func:`tasks.tasks_list.to_file`)
        """
        try:
            tasks.tasks_list.to_file(fichier, self)
        except:
            LOGGER.warning("Fonction tasks.tasks_list.to_file non fonctionnelle")


    def __iter__(self):
        """Redéfinit l'itérateur sur un objet :py:class:`views.tasks_list.TasksListView` qui va permettre de
        l'explorer avec une boucle `for`

        :return: L'itérateur de type :`views.tasks_list.IterTasksListView`
        """
        return IterTasksListView(self)


