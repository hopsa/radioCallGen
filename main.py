import click

@click.command()
@click.option('--voicelines', help='filename for csv file with voice lines')
def file_to_sound(filename:str):
    return