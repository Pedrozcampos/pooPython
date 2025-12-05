class Canal:
    def __init__(self, nome, descricao, inscritos):
        self.nome = nome
        self.descricao = descricao
        self.inscritos = inscritos
        self.videos = []
        self.playlists = []

    def info_playlist(self):
        for playlist in self.playlists:
            print(playlist.titulo)
            playlist.info_videos()

    def add_playlist(self, playlist):
        if playlist not in self.playlists:
            self.playlists.append(playlist)
        else:
            print('Esta playlist ja foi adicionada')

    def remove_playlist(self, playlist):
        if playlist in self.playlists:
            self.playlists.remove(playlist)
        else:
            print('Esta playlist não existe')

    def inscrever(self, quantidade=1):
        self.inscritos += quantidade

    def postar(self, video):
        if video in self.videos:
            print("Esse vídeo já foi postado!")
            return
        self.videos.append(video)


class CanalEmpresarial(Canal):
    def __init__(self, nome, descricao, inscritos):
        super().__init__(nome, descricao, inscritos)
        self._equipe = []

    @property
    def equipe(self):
        return self._equipe

    def adicionar_membro_equipe(self, membro):
        if membro not in self._equipe:
            self._equipe.append(membro)
        else:
            print(f"O membro {membro} já está na equipe!")

    def remover_membro_equipe(self, membro):
        if membro in self._equipe:
            self._equipe.remove(membro)
        else:
            print(f"O membro {membro} não está na equipe!")


class Video:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao

        self.visualizacoes = 0
        self.likes = 0
        self.deslikes = 0
        self.comentarios = []

    def __repr__(self):
        return f"<{self.titulo}>"

    def assitir(self):
        self.visualizacoes += 1

    def gostei(self):
        self.likes += 1

    def nao_gostei(self):
        self.deslikes += 1

    def comentar(self, comentario):
        self.comentarios.append(comentario)

    def info(self):
        print(f"""Título: {self.titulo}
Descrição: {self.descricao}
{self.visualizacoes} Visualizações
{self.likes} Likes {self.deslikes} Deslikes
{self.comentarios}\n""")

class Playlist:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
        self.videos = []

    def adicionar_video_playlist(self, video):
        if video not in self.videos:
            self.videos.append(video)
        else:
            print(F'Este vídeo já está na playlist!')

    def remover_video_playlist(self, video):
        if video in self.videos:
            self.videos.remove(video)
        else:
            print(F'Este vídeo não está na playlist!')

    def info_videos(self):
        for video in self.videos:
            video.info()

##criação de canal
canal_pedrozo =  Canal('Pedrozo', 'Canal de Games', '200')
canal_microsoft = CanalEmpresarial('Microsoft', 'Empresa dona de vários títulos', '780000')

##criação de videos
video_minecraft = Video('Minecraft em busca da casa manual', 'Construindo uma casa manual')
video_forager = Video('Forager = FARMANDO MUITO', 'Farm infinito no forager!')
video_tutorial = Video('Tutorial farm forager iron', 'Aqui vou ensinar uma farm para vocês.')

##criar adicionar videos na playlist e a criação da playlist
playlist_minecraft = Playlist('Minecraft Casa Manual', 'Vídeos da serie em busca da casa manual')
playlist_minecraft.adicionar_video_playlist(video_minecraft)


playlist_forager = Playlist('Serie FORAGER', 'Vídeos da serie de forager')
playlist_forager.adicionar_video_playlist(video_forager)
playlist_forager.adicionar_video_playlist(video_tutorial)

##add playlists no canal
canal_pedrozo.add_playlist(playlist_minecraft)
canal_pedrozo.add_playlist(playlist_forager)


canal_pedrozo.info_playlist()