---
name: verify-video-seeking
description: Verify seeking and cutting video by keyframe in a Go port - timestamps, time bases, B-frames and the off-by-one frame. Use when porting a player, a thumbnailer, a clip exporter or code that builds ffmpeg seek and trim arguments from frame numbers or seconds.
---

# Verify Video Seeking (Keyframes, Time Bases, B-Frames)

A decoder can start only at a keyframe. To show the frame at a time, go back to a keyframe, decode forward and throw away what comes before. The port is wrong by one frame when it rounds a time that was exact, and by many when it takes the order of packets for the order of pictures.

## When to use

- Porting the seek of a player, a frame grabber, a clip cutter or a thumbnail strip.
- The port shows the frame before or after the original's, mostly at 29.97 or 23.976 frames per second.
- A clip starts with gray or broken pictures, or earlier than asked.

## Inspect the original

- Find the unit of its times: seconds as a float, milliseconds, or ticks of the stream's time base (1/90000, 1001/30000)?
- Find which frame it means by "at t": the one on screen at that moment, the nearest one, or the first one after it?
- Find whether the file's start time is subtracted. Many files do not start at 0, and some start below it.
- Find what it reads from a packet: the time to show it (PTS) or to decode it (DTS). With B-frames they are in different order.
- Find the exact arguments of any tool it calls. In ffmpeg, `-ss` before `-i` jumps to a keyframe first, after `-i` it decodes from the start; with `-c copy` a cut can begin only at a keyframe.

## Go traps and fixes

1. **Searching packets by PTS as if they were sorted.** Packets come in decode order: I0 P3 B1 B2. `sort.Search` over their PTS gives a wrong answer without an error. Look at every packet, or sort a copy.
2. **Taking the nearest keyframe before the picture in the file.** In an open group, B-frames that follow a keyframe are shown before it and need the group before. The keyframe must come earlier in the file and not be shown later than the picture.

```go
// Packet is one coded picture. Times are in ticks of the stream's time base.
type Packet struct {
	PTS int64
	Key bool
}

// seekPlan takes packets in decode order. show is the packet on screen at target, start the
// keyframe to decode from: decode start..show and drop every picture with a smaller PTS.
func seekPlan(packets []Packet, target int64) (start, show int, err error) {
	start, show = -1, -1
	for i, p := range packets {
		if p.PTS <= target && (show < 0 || p.PTS > packets[show].PTS) {
			show = i
		}
	}
	if show < 0 {
		return 0, 0, fmt.Errorf("no picture is on screen at %d", target)
	}
	for i, p := range packets[:show+1] {
		if p.Key && p.PTS <= packets[show].PTS {
			start = i
		}
	}
	if start < 0 {
		return 0, 0, fmt.Errorf("no keyframe before the picture at %d", target)
	}
	return start, show, nil
}
```

3. **Going through float seconds.** Frame 15 at 30000/1001 per second has the time 45045/90000. As floats, that time multiplied by the rate is a little under 15, and `int` makes it frame 14. Convert between time bases with whole numbers, and compare ticks.

```go
// frameTicks is the PTS of frame n at num/den frames per second in a time base of 1/timescale.
func frameTicks(n, num, den, timescale int64) int64 {
	ticks := new(big.Int).Mul(big.NewInt(n*den), big.NewInt(timescale))
	ticks.Add(ticks.Lsh(ticks, 1), big.NewInt(num)) // to the nearest tick
	return ticks.Div(ticks, big.NewInt(2*num)).Int64()
}
```

4. **Formatting a time for a command line.** `fmt.Sprint(0.00001)` prints `1e-05`. Use `strconv.FormatFloat(t, 'f', 6, 64)` or whole microseconds, as the original printed them.
5. **A duration taken from the frame count.** Files with a variable frame rate have no single rate. Use each picture's own time, and the last picture's time plus its length for the end.

## Prove it with go-anything

Test the arithmetic on lists of packets, not on video files. Take the lists from real files once (`ffprobe -show_packets`) and keep them as cases:

```sh
go-anything record ./go/seek-go --inputs packet-lists.jsonl
go-anything coverage ./go/seek-go --interval seek_plan:1:0:90000
go-anything diff ./go/seek-go
go-anything fuzz ./go/seek-go --cases 500
go-anything app record --fresh clips --inputs seeks.jsonl . -- python3 grab.py
go-anything gate ./go/seek-go
```

For the whole program, print a number burned into each picture of a test clip, or a hash of the decoded pixels, instead of comparing encoded files.

## Checklist

- [ ] The times just before, exactly at and just after a frame were recorded.
- [ ] A stream with B-frames, one with open groups and one that does not start at 0 were recorded.
- [ ] Frame numbers go to ticks and back unchanged for 24000/1001, 25, 30000/1001 and 60.
- [ ] A time before the first and after the last picture does what the original does.
- [ ] The arguments given to external tools are equal, word for word.

## Does not cover

- Cutting the sound that belongs to it: see [verify-audio-cuts](../verify-audio-cuts/SKILL.md).
- Keeping the pictures that were grabbed: see [verify-thumbnail-cache](../verify-thumbnail-cache/SKILL.md).
