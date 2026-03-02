from . import note
import os

class Beatmap:
    """
        Everything has defaults

        *columns* is the amount of columns
        *songfilename* is the filename of the song
        *title* is the name of the song
        *artist* is the artist of the song
        *creator* is your name! you wrote the code to generate it, after all
        *source* is where the song came from (like a game or a movie)
        *hpdrainrate* is hp drain rate 🤔
        *overalldifficulty* is the difficulty
        *bpm* is the beats per minute
    """
    def __init__(self,columns=4,songfilename="audio.mp3",title="HolderTitle",artist="Holder",creator="HolderGenerator",source="Python",hpdrainrate=8,overalldifficulty=7,bpm=120):
        self.columns = columns
        self.songfilename = songfilename
        self.title = title
        self.artist = artist
        self.creator = creator
        self.source = source
        self.hpdrain = hpdrainrate
        self.overalldifficulty = overalldifficulty
        self.bpm = bpm
        self.notelist = []
    
    def add_note(self,column=0,time=5000,holdtime=0):
        """
        column is on which column the note will appear
        time is in milliseconds and when the note appear
        holdtime is in milliseconds and how long the note should be held, 0 is a tap
        """

        if column < 0:
            raise ValueError("column must be equal or greater than 0")
        elif column > self.columns-1:
            if column == self.columns:
                raise ValueError(f"the column range is 0-{self.columns-1} with {self.columns} columns")
            else:
                raise ValueError(f"column must be no greater than {self.columns-1}")

        self.notelist.append(note.Note(column,time,holdtime))
    
    def export(self):
        """
        Exports the .osu file, instructions on how to put in osu!:

        Save the output of this to a .osu file, and put it in a folder that also has the name of the song (the same as songfilename)

        The way you name the .osu file doesn't matter, only that it ends with .osu

        Then compress them with .zip, and rename the zipped file to whatever it was, but ending with .osz (like 'mysong.osz')
        """

        hitobjects = ""
        for note in self.notelist:
            notetype = "1"
            holdingend = note.time+note.holdtime
            if note.holdtime > 0:
                notetype = "128"
            if note.holdtime == 0:
                holdingend = 0
            #64,192,8000,1,0,0:0:0:0:0:
            #192,192,9000,128,0,12000:0:0:0:0:
            #thisHitObject = f"{int((note.column+0.5)*512/self.columns)},192,{note.time},{notetype},0,{holdingend},0:0:0:0"
            thisHitObject = f"{int((note.column+0.5)*512/self.columns)},192,{note.time},{notetype},0,{holdingend}:0:0:0:0"
            hitobjects = hitobjects+thisHitObject+"\n"


        outputtext = f"""osu file format v14

[General]
AudioFilename:{self.songfilename}
Mode:3

[Metadata]
Title:{self.title}
Artist:{self.artist}
Creator:{self.creator}
Version:Normal
Source:{self.source}

[Difficulty]
HPDrainRate:{self.hpdrain}
CircleSize:{self.columns}
OverallDifficulty:{self.overalldifficulty}

[TimingPoints]
0,{60/self.bpm*1000},4,2,0,0,1,0

[HitObjects]
{hitobjects}"""

    
        return outputtext
    
    def export_to_file(self,filename="output.osu"):
        """
        Like export, but it does the heavy lifting of putting it in a file for you
        """
        outputdir = os.path.join(os.getcwd(),filename)

        outputfile = open(outputdir,"w")
        outputfile.write(self.export())
        outputfile.close()