# pysu (!)

Simple python beatmap manipulator, meant for creation of all modes available on osu!. Right now, only osu!mania is supported.
From now on, osu!mania will be referred to as just mania.

# Installation

Clone:
```bash
git clone https://github.com/math0171512/pysu
```
cd into it:
```bash
cd pysu
```

Now `pysu` is the library you're looking for.

# Examples

## mania

Creating a thousand notes:
```python
from pysu import mania

beatmap = mania.Beatmap(
    title="PysuHaha",
    artist="SongsArtist",
    source="Python"
)
#all parameters have defaults!

for i in range(0,1000):
    beatmap.add_note(i%4,i*50)
#create a thousand notes

beatmap.export_to_file("mybeatmap.osu")
#export your beatmap
```

Change key count and add a holding note:
```python
from pysu import mania

beatmap = mania.Beatmap(
    columns=7,
    title="HoldingNotesExample",
    artist="NoteHolderPro",
    source="PythonManiac"
)
#all parameters have defaults!

beatmap.add_note(3,3000,2000)
#add a note in the 4th column in the 3rd second mark, which is held for 2 seconds

beatmap.export_to_file()
#export your beatmap (default filename is "output.osu")
```
