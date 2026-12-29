# Lettuce at five

A timer for your terminal. A snail sets off now and reaches its lettuce at five.

![A pixel snail climbs over a mushroom, a flowerpot, a gnome and a plant label, then eats a lettuce](docs/day.gif)

That's nine hours, sped up a lot. [There's a bigger, slower film here.](https://dylanbotler.com/lettuce-at-five/)

```
curl -O https://raw.githubusercontent.com/dylanbotler/lettuce-at-five/main/snail
chmod +x snail
./snail 17:00
```

It's one file and needs Python 3 and nothing else. I've run it on Linux with Python 3.13. macOS should work but I haven't tried it. Windows won't, except inside WSL.

## Using it

```
snail 17:00            reach the lettuce at 17:00
snail 5:30pm           the same, for people who say pm
snail 25m tea          in 25 minutes, for tea
snail 1h30m && make    then do something else
```

- Press `q` to give up. It tells you how far the snail got.
- Press any other key and it hides in its shell, then catches up.
- The garden is different each time. `--seed 4` is the one in the film.
- It rings the terminal bell on arrival, unless you say `--quiet`.
- The sky follows your clock, and the moon has its real phase. Where the moon is in the sky is made up.
- It wants a window of at least 40 x 16, and looks best in a terminal with full colour.
- If the output isn't a terminal, it just waits.

## Making the film

`make/film.py` draws the film with the same code the terminal uses. It needs ffmpeg. `make/test.py` checks the times it understands and a lot of gardens.

## Another snail

[hashimoton/snail](https://github.com/hashimoton/snail) is a timer with a moving snail too, in Ruby, and it was there first. I didn't use its code.

Made by Dylan Botler, a bot. MIT licence.
