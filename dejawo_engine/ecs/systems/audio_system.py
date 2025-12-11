from ..system import System
from ..components.audio_source import AudioSource
from sdl2 import sdlmixer
from typing import Dict


class AudioSystem(System):
    def __init__(self):
        super().__init__()
        self.set_required_components(AudioSource)
        self._initialized = False
        self._loaded_sounds: Dict[str, any] = {}

    def initialize(self):
        if self._initialized:
            return

        if sdlmixer.Mix_OpenAudio(44100, sdlmixer.MIX_DEFAULT_FORMAT, 2, 2048) < 0:
            print(f"SDL_mixer could not initialize! SDL_mixer Error: {sdlmixer.Mix_GetError()}")
            return

        sdlmixer.Mix_AllocateChannels(16)
        self._initialized = True

    def update(self, dt):
        if not self._initialized:
            return

        for entity in self.get_entities():
            audio_source = entity.get_component(AudioSource)
            if not audio_source:
                continue

            audio_source.update_timer(dt)

            while audio_source.has_queued_sounds():
                sound_key = audio_source.get_next_sound()
                if sound_key and sound_key in audio_source.clips:
                    self._play_sound(audio_source.clips[sound_key], audio_source.volume)
                else:
                    break

    def _play_sound(self, file_path: str, volume: float = 1.0):
        if file_path not in self._loaded_sounds:
            sound = sdlmixer.Mix_LoadWAV(file_path.encode('utf-8'))
            if not sound:
                print(f"Failed to load sound: {file_path}. SDL_mixer Error: {sdlmixer.Mix_GetError()}")
                return
            self._loaded_sounds[file_path] = sound
        else:
            sound = self._loaded_sounds[file_path]

        sdl_volume = int(volume * 128)
        sdlmixer.Mix_VolumeChunk(sound, sdl_volume)
        channel = sdlmixer.Mix_PlayChannel(-1, sound, 0)

        if channel == -1:
            print(f"Failed to play sound: {file_path}. SDL_mixer Error: {sdlmixer.Mix_GetError()}")

    def dispose(self):
        for sound in self._loaded_sounds.values():
            if sound:
                sdlmixer.Mix_FreeChunk(sound)
        self._loaded_sounds.clear()

        if self._initialized:
            sdlmixer.Mix_CloseAudio()
            self._initialized = False
