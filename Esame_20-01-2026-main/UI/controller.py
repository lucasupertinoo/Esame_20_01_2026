import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def popola_dd(self, elementi):
        self._view.ddArtist.options = []
        for e in elementi:
            self._view.ddArtist.options.append(ft.DropdownOption(key=str(e.id), text=e.name))
        self._view.ddArtist.update()

    def handle_create_graph(self, e):
        minimo = self._view.txtNumAlbumMin.value

        try:
            minimo = int(minimo)
        except ValueError:
            self._view.show_alert("Inserisci un valore valido!")
            return

        if minimo <= 0:
            self._view.show_alert("Inserisci un valore valido!")
            return

        if not self._model.build_graph(minimo):
            self._view.show_alert("Errore di accesso al database")
            return

        self._view.txt_result.controls.clear()

        self._view.txt_result.controls.append(
            ft.Text(f" Numero di nodi: {self._model.graph.number_of_nodes()}"))
        self._view.txt_result.controls.append(
            ft.Text(f" Numero di collegamenti: {self._model.graph.number_of_edges()}"))

        self._view.ddArtist.disabled = False
        self._view.ddArtist.value = None
        self._view.btnArtistsConnected.disabled = False
        self.popola_dd(self._model.graph.nodes())
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False
        self._view.update_page()

    def handle_connected_artists(self, e):
        if self._view.ddArtist.value is None:
            self._view.show_alert("Seleziona un artista!")
            return
        nome = self._model._artists[int(self._view.ddArtist.value)]
        coppie = self._model.collegati(nome)
        if not coppie:
            self._view.show_alert("Nessun artista collegato!")
            return

        coppie = sorted(coppie.items(), key=lambda x: x[1])

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Artisti direttamente collegati: "))

        for elemento in coppie:
            self._view.txt_result.controls.append(
            ft.Text(f"{elemento[0]} - peso {elemento[1]}"))

        self._view.update_page()

    def genera_percorso(self, e):

        if not self._view.txtMaxArtists.value:
            self._view.show_alert("Immettere un valore!")
            return
        MaxArtists = self._view.txtMaxArtists.value

        if not self._view.txtMinDuration.value:
            self._view.show_alert("Immettere un valore!")
            return
        MinDuration = self._view.txtMinDuration.value

        try:
            MaxArtists = int(MaxArtists)
        except ValueError:
            self._view.show_alert("Inserire un numero valido!")
            return

        try:
            MinDuration = float(MinDuration)
        except ValueError:
            self._view.show_alert("Inserire un numero valido!")
            return

        if MaxArtists < 1 or MaxArtists > len(self._view.ddArtist.options):
            self._view.show_alert(f"La lunghezza deve essere compresa tra 1 e {len(self._view.ddArtist.options)}")
            return

        if MinDuration <= 0:
            self._view.show_alert(f"Inserire una durata corretta")
            return

        if self._view.ddArtist.value is None:
            self._view.show_alert("Selezionare un artista!")
            return
        artista = self._model._artists[int(self._view.ddArtist.value)]
        artisticondurata = self._model.artisticondurata(MinDuration)

        if artisticondurata is None:
            self._view.show_alert("Errore di accesso al database")
            return

        percorso, costo = self._model.cerca_cammino_massimo(MaxArtists, artista, artisticondurata)
        if not percorso:
            self._view.show_alert("Nessun percorso trovato!")
            return

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Cammino di peso massimo:"))
        for i, elemento in enumerate(percorso, 1):
            self._view.txt_result.controls.append(ft.Text(f"{i}. {elemento}"))
        self._view.txt_result.controls.append(ft.Text(f"Cammino di peso massimo: {costo}"))

        self._view.update_page()
