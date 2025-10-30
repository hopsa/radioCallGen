import click
from gtts import gTTS
from io import BytesIO
from pathlib import Path

@click.command()
@click.option('--voicelines', help='filename for csv file with voice lines')
def file_to_sound(voicelines:str):
    with open(voicelines, mode="r") as file:
        for line in file.readlines():
            splitline=line.split(',', maxsplit=1)
            title=splitline[0]+".mp3"
            if len(splitline) <2:
                raise "line must have title and body separated by a comma.  "+line
            else:
               voiceline_to_sound(voiceline=splitline[1], title= title)


def voiceline_to_sound(voiceline:str, title:str):
    tts = gTTS(voiceline)
    #todo check if file already exists, check if file+number exists, store as file+(number+1)
    p=Path('.') / title
    tts.save(p.name)
    return


if __name__ == '__main__':
    file_to_sound()

