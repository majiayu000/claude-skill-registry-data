---
name: verify-audio-cuts
description: Verify cutting, joining and crossfading audio in a Go port sample by sample - positions, rounding, fade gains and channel layout. Use when porting an editor's render path, a podcast or video cutter, silence removal, or code that computes ffmpeg trim and fade arguments.
---

# Verify Audio Cuts (Sample Positions, Rounding, Crossfades, Channels)

A cut that is one frame off cannot be heard once and is out of sync after a hundred cuts. Audio code turns times into frame numbers, and languages round differently. In this guide a frame is one sample for every channel, so a stereo frame is two numbers.

## When to use

- Porting code that trims, joins, fades or mixes PCM, or that computes such positions for a tool.
- Sound and picture drift apart over a long timeline, or a click is heard at each join.
- Left and right are swapped after a cut, or the center channel comes out of the wrong speaker.

## Inspect the original

- Find the unit of every position: seconds as a float, milliseconds, ticks of a time base, frames, or samples counted over all channels?
- Find how a time becomes a frame: cut off, rounded, and where do halves go? Python's `round` takes halves to the even number, JavaScript's `Math.round` takes them up, Go's `math.Round` takes them away from zero.
- Find whether each length is rounded, or each position. Only positions add up.
- Find the fade: its length in frames, its curve (linear, equal power), whether its ends reach 0 and 1, and whether the overlap makes the result shorter.
- Find the order of the channels. WAV has center third in 5.1, AAC has it first.
- Find how floats become 16-bit numbers: times 32767 or 32768, rounded or cut off, and what is done above 1.0.

## Go traps and fixes

1. **`int(seconds * rate)` cuts off.** `0.29 * 100` is 28.999... in binary, so it becomes 28. Keep times as whole ticks of a time base, and divide once.
2. **Rounding each length and adding them up.** Every cut adds up to half a frame of error. Round the positions on the timeline and take the lengths from their differences.

```go
// frameAt is the frame at a time given in ticks, halves rounded up. Times are not negative.
func frameAt(ticks, ticksPerSecond, rate int64) int64 {
	whole, part := ticks/ticksPerSecond, ticks%ticksPerSecond
	return whole*rate + (2*part*rate+ticksPerSecond)/(2*ticksPerSecond)
}

// segmentFrames gives the length of each segment between cuts, so that they add up to the whole.
func segmentFrames(cuts []int64, ticksPerSecond, rate int64) []int64 {
	var lengths []int64
	for i := 1; i < len(cuts); i++ {
		from, to := frameAt(cuts[i-1], ticksPerSecond, rate), frameAt(cuts[i], ticksPerSecond, rate)
		lengths = append(lengths, to-from)
	}
	return lengths
}
```

3. **One gain per sample in interleaved data.** The gain belongs to the frame: with `i/len` over the raw slice, the right channel is always a little further into the fade than the left. A cut at an odd index of a stereo slice swaps the channels.

```go
// crossfade joins two interleaved clips over fade frames with linear gains that add up to 1.
func crossfade(a, b []float32, fade, channels int) ([]float32, error) {
	n := fade * channels
	if channels < 1 || fade < 0 || len(a)%channels != 0 || len(b)%channels != 0 || n > len(a) || n > len(b) {
		return nil, errors.New("the clips must be whole frames and at least as long as the fade")
	}
	out := slices.Clone(a[:len(a)-n])
	tail := a[len(a)-n:]
	for i := range n {
		in := (float32(i/channels) + 0.5) / float32(fade)
		out = append(out, tail[i]*(1-in)+b[i]*in)
	}
	return append(out, b[n:]...), nil
}
```

4. **Converting a float above the range.** `int16(x)` for a float outside its range is not defined by Go and differs between processors. Limit the value first, then round as the original rounds.
5. **Codecs add frames.** An AAC or MP3 encoder puts silent frames in front, and the file says how many to skip. Compare decoded PCM, not compressed files.

## Prove it with go-anything

Compare the numbers exactly, and the rendered samples as raw floats within a tolerance that you can explain:

```sh
go-anything record ./go/cuts-go --inputs timelines.jsonl
go-anything diff ./go/cuts-go
go-anything app record --fresh clips --float-file out.raw=f32le --float-tolerance 1e-7 --inputs renders.jsonl . -- python3 render.py
go-anything app replay . --build ./go/app/app
go-anything gate ./go/cuts-go
```

## Checklist

- [ ] The lengths of all segments add up to the length of the timeline, for 44100 and 48000 Hz.
- [ ] Times that fall exactly between two frames were recorded.
- [ ] A fade of two constant clips stays constant, and both channels have the same gain.
- [ ] A 5.1 file with a different tone in each channel keeps each tone in its place.
- [ ] Clips shorter than the fade, empty clips and mono were recorded.

## Does not cover

- Cutting the picture: see [verify-video-seeking](../verify-video-seeking/SKILL.md).
- Choosing one of several audio tracks: see [port-track-selection](../port-track-selection/SKILL.md).
