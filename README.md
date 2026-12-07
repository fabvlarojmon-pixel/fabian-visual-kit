# Fabián Visual Kit

A starter toolkit for freelance video editors and small content teams. It includes Spanish-language templates for planning and shooting short-form videos, a worked example for a volleyball training reel, and a Python tool for reviewing SRT captions.

This is the first public version. The volleyball reel is a fictional example.

## Start here

1. Copy the [short-form script template](templates/guion-reel.md) and review the [completed volleyball example](examples/reel-voleibol.md).
2. Use the [shoot checklist](templates/checklist-rodaje.md) before filming and before leaving the location.
3. Use the [subtitle review guide](templates/revision-subtitulos.md) before exporting.

## Check an SRT file

Requires Python 3.10 or later. No packages to install.

```bash
python3 check_srt.py examples/subtitulos.srt
python3 check_srt.py path/to/your-subtitles.srt --max-characters 42 --min-seconds 1
```

The tool reports the cue numbers and timestamps for lines longer than the chosen character limit or cues shorter than the chosen duration. The defaults are starting points for a manual review. The tool does not modify the source file. Exit codes are 0 for a clean review, 1 for flagged cues, and 2 for an unreadable file or invalid SRT structure.

## Contribute

Open an issue with a workflow you would like to see covered, or submit a pull request with a template or a fictional example that others can adapt.

## License

[MIT](LICENSE)
