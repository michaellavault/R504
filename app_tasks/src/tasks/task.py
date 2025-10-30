import logging

LOGGER = logging.getLogger(__name__)


class Task:
    """
    Classe modélisant une tâche.

    Avec :

    * son descriptif (attribut privé __description)
    * son état (attribut privé __state)
    """

    def __init__(self, description: str, state: bool = False):
        """Constructeur, avec un état valant par défaut :py:obj:`False`.

        :param description: Le descriptif à renseigner pour la tâche
        :param state: L'état à renseigner pour la tâche (par défaut :py:obj:`False`)
        """
        self.__description = description
        self.__state = state
        # Configuration de la journalisation pour l'objet
        LOGGER.debug(f"__init__ : Instantiation tâche {description}/{state}")

    @property
    def description(self) -> str:
        """Propriété `description` (*getter* et *setter*).

        :getter: La description de la tâche
        :setter: La nouvelle description
        """
        LOGGER.debug(f"Accès à description : {self.__description}")
        return self.__description

    @description.setter
    def description(self, nouvelle_description: str):
        """Setter de `__description'.

        :param nouvelle_description: La nouvelle valeur de la `__description`
        """
        if not self.__state:
            LOGGER.debug(f"description: {nouvelle_description}")
            self.__description = nouvelle_description
        else:
            LOGGER.debug("Pas de nouvelle description")

    @property
    def state(self) -> bool:
        """Propriété `state`(*getter* et *setter*).

        :getter: Retourne l'état de la tâche.
        :setter: Change l'état de la tâche.
        """
        LOGGER.debug(f"Accès à description : {self.__state}")
        return self.__state

    @state.setter
    def state(self, nouveau_state: bool):
        """Setter de `__state'.

        :param nouveau_state: La nouvelle valeur de la `__state`
        """
        LOGGER.debug(f"description: {nouveau_state}")
        self.__state = nouveau_state

    def __eq__(self, autre_tache: 'Task') -> bool:
        """Indique si la tâche courante est la même que `autre_tache`
        (même descriptif, peu importe l'état ou la date)

        :param autre_tache: la tâche a comparé
        :return: :py:obj:`True` si même descriptif, :py:obj:`False` sinon
        """
        LOGGER.debug(f"Compare {self.description} à {autre_tache.description}")
        # Vérifier si les descriptions sont égales
        return self.description == autre_tache.description

    def change_state(self):
        """Modifie l'état de la tâche :
        devient `faite` si était `à faire` et réciproquement.
        """
        LOGGER.debug(f"Changement d'état de la tâche : {self.description} (état actuel : {self.state})")
        self.__state = not self.__state  # Change l'état
        LOGGER.debug(f"Nouvel état de la tâche : {self.state}")

    def __str__(self) -> str:
        """Représentation textuelle d'une tâche (sans date) sous la forme `"<descriptif> (<etat>)"`

        :return: La chaine de caractère représentant la tache
        """
        LOGGER.debug("Dans task.__str__")
        etat = "fait" if self.state else "à faire"
        return f"{self.description} ({etat})"


def main():
    """
    Tests manuels
    """
    tache1 = Task("Faire les courses")
    print(f"State : {tache1.state}")

    tache1.state = True
    print(f"State : {tache1.state}")


if __name__ == "__main__":
    # Configuration de la journalisation
    logging.basicConfig(level=logging.DEBUG)

    main()
