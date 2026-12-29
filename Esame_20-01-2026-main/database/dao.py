from database.DB_connect import DBConnect
from model.artists import Artists
from model.artist import Artist

class DAO:

    @staticmethod
    def get_coppie(n_album):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT A1.id as id1, A1.name as n1, A2.id as id2, A2.name as n2, COUNT(DISTINCT T1.genre_id) as totali
                    FROM artist A1, artist A2, album AL1, album AL2, track T1, track T2
                    WHERE A1.id = AL1.artist_id AND AL1.id = T1.album_id
                    AND A2.id = AL2.artist_id AND AL2.id = T2.album_id
                    AND A1.id < A2.id
                    AND T1.genre_id = T2.genre_id
                    AND A1.id IN (SELECT artist_id FROM album GROUP BY artist_id HAVING COUNT(*) >= %s)
                    AND A2.id IN (SELECT artist_id FROM album GROUP BY artist_id HAVING COUNT(*) >= %s)
                    GROUP BY A1.id, A1.name, A2.id, A2.name
                    """
        try:
            cursor.execute(query, (n_album, n_album))

            for row in cursor:
                coppie = Artists(
                    id1=row["id1"],
                    name1=row["n1"],
                    id2=row["id2"],
                    name2=row["n2"],
                    totali=row["totali"],
                )
                result.append(coppie)

        except Exception as e:
                print(f"Errore query metodo_modello: {e}")
                result = None

        finally:
            cursor.close()
            conn.close()
        return result


    @staticmethod
    def get_artista(n_album):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT A.id, A.name
                    FROM artist A, album AL
                    WHERE A.id = AL.artist_id
                    GROUP BY A.id, A.name
                    HAVING COUNT(*) >= %s
                    """
        try:
            cursor.execute(query, (n_album,))

            for row in cursor:
                artista = Artist(
                    id=row["id"],
                    name=row["name"],
                )
                result.append(artista)

        except Exception as e:
                print(f"Errore query metodo_modello: {e}")
                result = None

        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_durata(durata):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        durata = durata * 60000
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT A.id
                    FROM artist A, album AL , track T
                    WHERE A.id = AL.artist_id AND AL.id = T.album_id
                    AND T.milliseconds >= %s
                """
        try:
            cursor.execute(query, (durata,))

            for row in cursor:
                result.append(row["id"])

        except Exception as e:
            print(f"Errore query metodo_modello: {e}")
            result = None

        finally:
            cursor.close()
            conn.close()
        return result
