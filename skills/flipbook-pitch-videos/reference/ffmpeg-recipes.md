# FFmpeg recipes

Always inspect inputs first:
```bash
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact input.mp4
```
Write every output to `out/`. Never overwrite the source file.

## Trim (exact, re-encodes)
```bash
ffmpeg -ss 00:00:12.5 -to 00:00:31 -i input.mp4 -c:v libx264 -crf 18 -preset medium -c:a aac out/trimmed.mp4
```
Use `-c copy` only for rough cuts; it can only cut on keyframes.

## Join clips of the same format
```bash
printf "file '%s'\n" clip1.mp4 clip2.mp4 clip3.mp4 > out/list.txt
ffmpeg -f concat -safe 0 -i out/list.txt -c copy out/joined.mp4
```
If the clips differ in size, fps or codec, first scale each one to 1920×1080 at 30 fps (see below), then join.

## Normalize to 1080p 30 fps
```bash
ffmpeg -i input.mov -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac out/normalized.mp4
```

## Speed up a screen recording 2×
```bash
ffmpeg -i demo.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" out/demo-2x.mp4
```

## Replace audio with a voiceover
```bash
ffmpeg -i video.mp4 -i voiceover.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest out/with-vo.mp4
```

## Music under voiceover with ducking
```bash
ffmpeg -i video.mp4 -i music.mp3 -filter_complex \
"[1:a]volume=0.5[m];[m][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=400[ducked];[ducked][0:a]amix=inputs=2:duration=first[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac out/with-music.mp4
```

## Fade in and out (video and audio)
```bash
ffmpeg -i input.mp4 -vf "fade=t=in:st=0:d=0.5,fade=t=out:st=74.5:d=0.5" -af "afade=t=in:d=0.5,afade=t=out:st=74.5:d=0.5" out/faded.mp4
```
Set `st` for the fade out to the duration minus the fade length.

## Burn in captions from an SRT file
```bash
ffmpeg -i video.mp4 -vf "subtitles=captions.srt:force_style='FontName=Inter,FontSize=22,PrimaryColour=&HFFFFFF&,BackColour=&H80000000&,BorderStyle=4,MarginV=60'" -c:a copy out/captioned.mp4
```

## Vertical cut (9:16) from 16:9
```bash
ffmpeg -i pitch.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out/pitch-vertical.mp4
```
A center crop cuts off side content. For pitch videos, re-render the Remotion composition at 1080×1920 instead whenever possible.

## Compress for email or upload (target ~25 MB for 75 s)
```bash
ffmpeg -i pitch.mp4 -c:v libx264 -b:v 2500k -maxrate 3000k -bufsize 5000k -preset slow -c:a aac -b:a 128k out/pitch-small.mp4
```

## GIF preview (first 6 s)
```bash
ffmpeg -t 6 -i pitch.mp4 -vf "fps=15,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" out/preview.gif
```
