import pytest

import tasks.task


class TestTask:
    """
    Tests de la classe Task.
    """

    def test_getter_description(self):
        """Teste le getter de `__description` d'une tâche (via sa propriété description)."""
        # Initialisation des entrées du test
        tache = tasks.task.Task("A faire rapidement", state=False)
        # Instructions que l'on souhaite tester
        val = tache.description
        # Comparaison entre le résultat effectif et escompté
        assert val == "A faire rapidement"

    def test_setter_description(self):
        """Teste le setter de `__description` d'une tâche (via sa propriété description)."""
        # Initialisation des entrées du test
        tache = tasks.task.Task("A faire rapidement", state=False)
        # Instructions que l'on souhaite tester
        tache.description = "toto"
        # Comparaison entre le résultat effectif et escompté (ici une nouvelle description)
        assert tache.description == "toto"

    def test_setter_description_si_fait(self):
        """Teste le setter de `__description` d'une tâche (via sa propriété description)."""
        # Initialisation des entrées du test
        tache = tasks.task.Task("A faire rapidement", state=True)
        # Instructions que l'on souhaite tester
        tache.description = "toto"
        # Comparaison entre le résultat effectif et escompté (ici une nouvelle description)
        assert tache.description != "toto"

    def test_eq_meme_description(self):
        """Teste le setter de `__description` d'une tâche (via sa propriété description)."""
        tache1 = tasks.task.Task("A faire rapidement", state=True)
        tache2 = tasks.task.Task("A faire rapidement", state=False)
        assert tasks.task.Task.__eq__(tache1,tache2)

    def test_eq_pas_meme_description(self):
        """Teste le setter de `__description` d'une tâche (via sa propriété description)."""
        tache1 = tasks.task.Task("A faire rapidement", state=True)
        tache2 = tasks.task.Task("A faire lentement", state=False)
        assert not tasks.task.Task.__eq__(tache1,tache2)

    def test_change_state_true_vers_false(self):
        """Teste la fonction change_state d'une tâche"""
        tache1 = tasks.task.Task("A faire rapidement", state=True)
        tasks.task.Task.change_state(tache1)
        assert not tache1.state

    def test_change_state_false_vers_true(self):
        """Teste la fonction change_state d'une tâche"""
        tache1 = tasks.task.Task("A faire rapidement", state=False)
        tasks.task.Task.change_state(tache1)
        assert tache1.state

    @pytest.mark.parametrize("etat_ini, etat_final",
                             [
                                 pytest.param(False, True, id="a faire->fait"),
                                 pytest.param(True, False, id="fait->a faire")
                             ])
    def test_change_state(self, etat_ini, etat_final):
        tache = tasks.task.Task("Un descriptif", state=etat_ini)
        tache.change_state()
        assert tache.state == etat_final

    def test_str_tache_a_faire(self):
        """Test de la représentation textuelle d'une tâche à faire."""
        tache = tasks.task.Task("Acheter du pain", state=False)
        assert str(tache) == "Acheter du pain (à faire)"

    def test_str_tache_faite(self):
        """Test de la représentation textuelle d'une tâche faite."""
        tache = tasks.task.Task("Faire les courses", state=True)
        assert str(tache) == "Faire les courses (fait)"

