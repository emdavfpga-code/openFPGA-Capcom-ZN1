<p align="center"><img src="Capcom-ZN1.png" width="521" alt="EmDav Capcom ZN-1 five-game collection"></p>

# Capcom ZN-1 for Analogue Pocket

**EmDav · v0.3.2 · Early Release**

Five arcade games share one FPGA design. Each has its own **Arcade** entry. **Arcade Multi → Capcom ZN-1** opens a five-game menu. All five games were playtested on a physical Analogue Pocket with the same bitstream. All five also start from the Capcom ZN-1 menu on a physical Pocket in v0.3.1.

[Download the Pocket package](https://github.com/emdavfpga-code/openFPGA-Capcom-ZN1/releases/download/v0.3.2/EmDav-Capcom-ZN1-Pocket-v0.3.2.zip) · [Source and release notes](https://github.com/emdavfpga-code/openFPGA-Capcom-ZN1/releases/tag/v0.3.2)

**New in v0.3.2** · All five game instances include a matching MRA in the Pocket ZIP. The v0.3.1 bitstream, game settings and packed images are unchanged.

## Pocket screenshots

Captured directly on the handheld. The red DBG marker comes from the Pocket's developer mode.

| Game | Title | Gameplay |
| --- | --- | --- |
| Street Fighter EX | ![Street Fighter EX title](sfex-title.png) | ![Ken and Ryu ready for round one](sfex-play.png) |
| Street Fighter EX Plus | ![Street Fighter EX Plus title](sfexp-title.png) | ![Street Fighter EX Plus match](sfexp-play.png) |
| Star Gladiator | ![Star Gladiator title](star-title.png) | ![Hayato versus June](star-play.png) |
| Battle Arena Toshinden 2 | ![Toshinden 2 title](ts2-title.png) | ![Eiji versus Gaia](ts2-play.png) |
| Gallop Racer | ![Gallop Racer title](gallop-title.png) | ![Gallop Racer from the saddle](gallop-play.png) |

<details><summary>Gallop Racer · Horse selection and course preview</summary>

| Choose a horse | Preview the course |
| --- | --- |
| ![Gallop Racer field](gallop-select.png) | ![Gallop Racer course](gallop-track.png) |

</details>

## Installation

1. Extract the **Pocket** ZIP to your microSD root. Merge the Assets, Cores, Platforms and Tools folders. Enable platform grouping to see Arcade and Arcade Multi.
2. Supply your own dumps. Game ROMs, BIOS, security data and DSP firmware are excluded. Each game requires the Capcom ZN-1 BIOS set `coh1000c.zip` containing `m534002c-13.ic353` and `cp01.ic652`, plus the 24,576-byte `dl-1425.bin` for this fixed loader layout. The packer also accepts these files loose.
3. Use Python 3.9 or newer to run [pack.py](pack.py) from the Tools/CapcomZN1 folder. Pass the game ID followed by the archives or loose files. Include the parent set if your clone lacks shared files. The packer checks contents by CRC32 and verifies the finished SHA-256 against the exact playtested image.

| Game | ID | Typical input | Game key | Output |
| --- | --- | --- | --- | --- |
| Street Fighter EX (USA) | sfexu | sfexu.zip + sfex.zip | cp04 | sfexu.rom |
| Street Fighter EX Plus (USA) | sfexp | sfexp.zip | cp04 | sfexp.rom |
| Star Gladiator (USA) | starglad | starglad.zip | cp03 | starglad.rom |
| Battle Arena Toshinden 2 (Europe) | ts2 | ts2.zip | cp02 | ts2.rom |
| Gallop Racer (English) | glpracr | glpracr.zip | cp05 | glpracr.rom |

For example, from a folder containing the input files, with the card mounted as D on Windows, run

```powershell
python D:/Tools/CapcomZN1/pack.py sfexp sfexp.zip coh1000c.zip dl-1425.bin --root D:/
```

If the key is a separate file, add its filename after the archives. Repeat for each game. The `--root` option puts a verified copy in each menu's folder and refuses to replace different files. Without it, the packer creates one image in the current folder. Each image is 30,679,056 bytes.

For manual installation, put each image in `Assets/capzn1/common/` for Arcade Multi and in its individual `Assets/<platform>/common/` folder for Arcade. In table order the platform IDs are `zn1sfex`, `zn1sfexp`, `zn1star`, `zn1ts2` and `zn1gall`.

### Building with MRA files

The Pocket release ZIP contains one same-name MRA beside each JSON in **Assets/capzn1/EmDav.CapcomZN1/**. No separate download is needed. You can use these files or the [repository copies](mra) with [mra-tools-c](https://github.com/mist-devel/mra-tools-c) instead of `pack.py`. Both produce the same images.

1. Put the game ZIPs from the table, `coh1000c.zip` and `qsound_hle.zip` (containing `dl-1425.bin`) in one folder. Each game key must be inside one of the ZIPs. For Street Fighter EX, `cp04` can also come from `sfexp.zip`.
2. Run the tool for each game. Replace `roms` with your ZIP folder and `D:/` with your card.

```powershell
./mra.exe -v -z roms -O D:/Assets/capzn1/common "D:/Assets/capzn1/EmDav.CapcomZN1/Street Fighter EX Plus.mra"
```

3. Check for `MD5s match!`. If you see `part not found` or `md5 mismatch`, delete the output and check your files, because the tool saves the image even when it is wrong. A warning that `qsound.zip` was not found is normal if you use `qsound_hle.zip`.
4. For the individual Arcade entries, copy each image to its `Assets/<platform>/common/` folder.
## Controls

**Select** inserts a credit. **Start** begins play. Use the D-pad for movement and A, B, X, Y, L and R for buttons 1–6. Functions vary by game. Sleep is disabled.

## Early Release limitations

- The five tests reached gameplay and exited normally. Pocket debug logs do not measure gameplay FPS or prove long-term stability.
- Quartus timing closure is incomplete. Worst reported slack was −9.907 ns setup, −0.106 ns hold and −5.089 ns reset recovery. Some paths remain unconstrained. Results may vary across devices and temperatures.
- Movie decoding is disabled. Some attract sequences may display incorrectly. The simplified SPU omits full envelopes, interpolation and reverb. Gallop Racer uses SPU audio only.

## Credits and source

Analogue Pocket port and packaging by **EmDav**. Based on [XelaNotPu's ZN-1 Capcom MiSTer core](https://github.com/XelaNotPu/ZN1-Capcom_MiSTer), [Robert Peip's PSX_MiSTer](https://github.com/MiSTer-devel/PSX_MiSTer) and [GuardianSoul's Pocket PlayStation work](https://github.com/GuardianSoul/openfpga-PlayStation). Thanks to Jose Tejada for JTDSP16, the T80 authors and the MiSTer contributors.

The combined FPGA work is GPL-3.0-or-later. Individual components retain their notices. Download the **EmDav-Capcom-ZN1-Source-v0.3.0-r1.zip** release asset for the Quartus project and build instructions. Game titles, artwork and trademarks belong to their respective owners.

## Support

This core is free and always will be. If you'd like to support my Pocket porting work, you can [buy me a coffee](https://buymeacoffee.com/emdavfpgav).

<a href="https://buymeacoffee.com/emdavfpgav"><img src="https://raw.githubusercontent.com/emdavfpga-code/openFPGA-Battletoads/1a2ee0d9f5565688d263b91995d32ef1c2679331/docs/images/buy-me-a-coffee-qr.png" alt="Buy Me a Coffee QR code" width="180"></a>
