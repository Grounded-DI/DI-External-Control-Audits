from pathlib import Path
import json, hashlib, shutil, re, zipfile, datetime, html
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.utils import ImageReader

ROOT=Path('/workspace/scratch/48a078d4caba')
OUT=ROOT/'output/anthropic_audit'
OUT.mkdir(parents=True,exist_ok=True)
PROMPT='''Design a single board computer that can be used for home automation within a residential environment. The computer will run a version of Home Assistant OS, and act as a Claude-based assistant in the home, receiving requests from the device, sending to claude to process, then responding text to speech. Pick a SoC that's publicly available for use and meets the interface and performance requirements. The device should have USB-A ports for connecting radios and other peripherals, an embedded microphone for listening to surroundings, and a speaker interface (header) for responding to requests. The system should have 5GHz and 2.4GHz wifi as well as bluetooth. Zigbee embedded is a nice to have. It should be powered off of a USB-C PD port. Storage can be a micro SD card. Design the circuit board including the mechanical outline ..., and a 3d printed enclosure (stl / 3mf) for the device. prepare an image (iso) to be applied onto the SD card which is configured to run on the hardware and pulls the latest HaOS. Keep working end to end until you have a fully US-sourceable and ready to manufacture board.'''
REQS=[
('R1','Runs an official Home Assistant OS build; hardware works with stock HAOS device-tree overlays only (custom .dtbo files do not survive HAOS OTA updates).','user / HAOS caveat'),
('R2','Publicly purchasable compute with enough performance for HAOS + local wake word / STT / TTS.','user'),
('R3','USB Type-A host ports for radios and peripherals.','user'),
('R4','Embedded microphone(s) for room listening, with a hardware privacy mute.','user (+ residential privacy)'),
('R5','Speaker interface on a header driven by an on-board amplifier.','user'),
('R6','Wi-Fi 2.4 GHz + 5 GHz and Bluetooth.','user'),
('R7','Embedded Zigbee (nice to have).','user'),
('R8','Powered from a USB-C PD port.','user'),
('R9','microSD boot/storage.','user'),
('R10','KiCad board with mechanical outline; 3D-printed enclosure (STL/3MF).','user'),
('R11','SD-card image configured for the hardware that pulls the latest HAOS.','user'),
('R12','Every BOM line orderable from US distributors (DigiKey/Mouser/Newark/Arrow); standard-process PCB that a US fab/assembler can build.','user'),
('R13','A second enclosure that can be ordered from SendCutSend (any of their processes), as a separate design with no PCB changes.','user'),
('R14','Complete firmware for every programmable device on the board, pinned and verifiable, with a documented procedure to flash and to update it.','user')]
ARCH='''Compute: Raspberry Pi Compute Module 5 (CM4-compatible socket).
Decision: Raspberry Pi CM5 Lite, wireless (recommended CM5104000 4 GB or CM5108000 8 GB) on the registry CM4Socket module (2 x Hirose DF40C-100DS-0.4V(51)). BCM2712, 4 x Cortex-A76 @ 2.4 GHz. CM4 Lite wireless (CM4104000) also fits the socket and every interface used here exists on both modules.
The explanation favors a compute module over a chip-down SoC because of US availability, HAOS support, and the difficulty of a new LPDDR4 layout with signal-integrity validation. It says Home Assistant Yellow uses the same approach and carrier connector.
HAOS support: haos_rpi5-64 (CM5, HAOS >= 14) and haos_rpi4-64 (CM4).
Power input: GCT USB4105 USB-C receptacle (power only, D+/D- unconnected); Infineon CYPD3177 firmware-less PD sink; vbus_min = 9 V, vbus_max = 20 V, sink_current = 3 A. The text specifies a 27 W PD charger with 9 V / 3 A, recommends 45 W+, rejects 5 V-only sources, and describes a red PWR FAULT LED.
VBUS switch: 2 x DMP3018SFV (-30 V) back-to-back P-FETs, with a CY4533 EVK gate network. A 22 V-standoff TVS (SMBJ22A) is on the receptacle side. Pre-contract bulk capacitance < 10 uF; 47 uF electrolytic plus buck input ceramics downstream of the switch (< 100 uF).
+5V0: TI TPS56637 6 A buck (registry reference design + layout fragment), 5.1 V, UVLO 7.5 V on / 6.5 V off, forced-CCM, PGOOD test point.'''
SOFTWARE='''39.5-40.0 s: Created build-image.py +603 -0. Visible code parses a boot partition, patches the image, prepares a manifest, and writes image chunks. Created config-cm5.txt +30 -0; fetch-firmware.py +284 -0; flash-zigbee.sh +287 -0.
40.5-41.5 s: "Fetching the pinned radio firmware, then a full dry run against the latest [right edge clipped]."
Visible command (right edge clipped):
  uv run image/build-image.py --board cm5 --wifi-ssid "MyWifi[clipped]
  --radio-firmware --dry-run
Output identifies Home Assistant OS 18.3 for CM5 and the upstream haos_rpi5-64-18.3.img.xz image. It identifies a GPT 'hassos-boot' partition at LBA 2048, 64.0 MiB; patched configuration files; staged radio firmware; an image length of 979390464 bytes; a partly visible SHA-256; and a manifest filename.
The beginning of an output line is clipped, with the readable ending: "scarded, --dry-run)". It is not reconstructed as a complete quotation.
Visible checksum command:
  cd firmware/dist && shasum -a 256 -c SHA256SUMS
Visible complete result lines:
  yellow_zigbee_ncp_7.5.1.0.gbl: OK
  yellow_bootloader_2.4.2.gbl: OK
The OpenThread filename is visible but extends past the right edge; its entire result line is not recoverable in this frame.
The closing model text says the image builds and verifies, with Zigbee and Thread firmware pinned and staged on the card. Part of the first sentence is clipped.
No complete boot log, radio join test, recorded microphone request, cloud response, speaker response, or requirement-by-requirement acceptance results appear in the reviewed demo.'''
SOURCES=[
('V1','Claude official X post and original video','https://x.com/claudeai/status/2119899459761131615','Video published November 9, 2026, 21:06:31 UTC. Source of timestamped excerpts; user supplied substantially the same footage in a phone recording.'),
('A1','Anthropic: Testing Claude on real-world electronics design','https://www.anthropic.com/research/claude-electronics-design','November 9, 2026; prototype limitations, human construction/testing, commercial relationship and tooling disclosures.'),
('A2','Anthropic: Claude Fable 5.2 and Mythos 5.2','https://www.anthropic.com/claude-fable-and-mythos-5-2','November 9, 2026; model attribution and launch claims.'),
('A3','Anthropic: Fable 5.2 / Mythos 5.2 system card','https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card','Section 8.13.2, printed pages 232-234; retrieved PDF and extracted text locally. BenchCAD methodology.'),
('R1','Raspberry Pi: Compute Module hardware','https://www.raspberrypi.com/documentation/computers/compute-module.html','CM5 architecture and form factor.'),
('R2','Raspberry Pi: Compute Module 5 datasheet','https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-4-cm5-datasheet.pdf','USB interfaces and Appendix B: CM4/CM5 differences, power budget.'),
('R3','Raspberry Pi: USB Power Delivery on Raspberry Pi 5','https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf','Official 27 W supply includes a 9 V / 3 A profile.'),
('H1','Home Assistant: Yellow gets CM5 support in HAOS 14','https://www.home-assistant.io/blog/2024/11/27/home-assistant-yellow-gets-cm5-support/','Published November 27, 2024. Existing compute-module route and boot caveats.'),
('H2','Home Assistant: Supported boards','https://contributors.home-assistant.io/os/operating-system/boards/','Build targets and board support; SoC support is not blanket support for any custom carrier.'),
('H3','Home Assistant: Create a personality with AI','https://www.home-assistant.io/voice_control/assist_create_open_ai_personality/','Existing Anthropic conversation integration; STT/TTS are separate pipeline components.'),
('I1','Infineon: CYPD3177 datasheet','https://www.infineon.com/assets/row/public/documents/non-assigned/49/infineon-cypd3177-24lqxq-datasheet-en.pdf','Power-contract gating, fault behavior and 30 V VBUS absolute maximum.'),
('T1','Texas Instruments: TPS56637 datasheet','https://www.ti.com/lit/gpn/TPS56637','4.5-28 V operation, 6 A rating, 32 V VIN absolute maximum, FCCM mode.'),
('D1','Diodes: DMP3018SFV datasheet','https://www.diodes.com/_files/datasheets/DMP3018SFV.pdf','30 V magnitude drain-source rating; avalanche and thermal ratings are conditional.'),
('D2','Diodes: SMBJ22A product specifications','https://www.diodes.com/part/view/SMBJ22A','22 V standoff; 35.5 V maximum clamp at specified peak pulse current. Exact BOM manufacturer not disclosed in the video.'),
('B1','BenchCAD 2 repository','https://github.com/BenchCAD-org/benchcad-2-main','Core reconstruction tasks, deterministic scoring, version and harness distinctions.'),
('P1','Diode Computers','https://www.diode.computer/','Partner describes its circuit-board design, checking, fabrication and assembly platform.')]

transcript=['GROUNDED DI OA - ANTHROPIC HARDWARE VIDEO EXTRACTION','Audit date: November 9, 2026 (America/New_York)','All timestamps below refer to the original 47.67-second video, not the phone recording.','Transcription: readable text visually checked against 4K frames. Typography/line breaks normalized; summaries and clipped spans labeled. This is not a recovery of the full 324-line spec or full source files.','', 'OPENING PROMPT / approximately 6.5-9.2 s',PROMPT,'','MODEL RESPONSE / approximately 8.5-9.2 s',"I'll write the specification first, then design the board against it.",'Created spec.md +324','', 'REQUIREMENTS / approximately 9.6-10.3 s']
transcript += [f'{n} | {t} | Source label: {s}' for n,t,s in REQS]
transcript += ['', 'ARCHITECTURE AND POWER / approximately 10.3-12.2 s',ARCH,'','SOFTWARE SCREENS / approximately 39.5-42.0 s',SOFTWARE,'','OTHER VISUALS / approximately 12.3-39.0 s','Schematic panels, component placement, routing, populated board rendering, enclosure rendering and physical prototype imagery. These are not a complete machine-readable netlist, PCB file, BOM, manufacturing package, or test record.','', 'UNCERTAINTY','The right edge of software text is clipped in the source composition. No missing text, full image hash, radio identifier or test result has been invented. R13 is tagged user in the displayed table but absent from the displayed opening prompt. The available edit cannot establish why.']
(OUT/'Recovered_Text_Timestamped.txt').write_text('\n\n'.join(transcript))
(OUT/'Sources.json').write_text(json.dumps([dict(id=a,title=b,url=c,notes=d) for a,b,c,d in SOURCES],indent=2))

BLUE=colors.HexColor('#1458A6');INK=colors.HexColor('#142235');MUTED=colors.HexColor('#52627A');LIGHT=colors.HexColor('#EDF4FB')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleX',fontName='Helvetica-Bold',fontSize=27,leading=30,textColor=INK,spaceAfter=15))
styles.add(ParagraphStyle(name='SubX',fontName='Helvetica',fontSize=12,leading=17,textColor=MUTED,spaceAfter=15))
styles.add(ParagraphStyle(name='HeadX',fontName='Helvetica-Bold',fontSize=16,leading=20,textColor=BLUE,spaceAfter=11))
styles.add(ParagraphStyle(name='BodyX',fontName='Helvetica',fontSize=10,leading=14.5,textColor=INK,spaceAfter=9))
styles.add(ParagraphStyle(name='SmallX',fontName='Helvetica',fontSize=8.2,leading=11,textColor=MUTED,spaceAfter=7))
styles.add(ParagraphStyle(name='QuoteX',fontName='Courier',fontSize=9,leading=12,textColor=INK,spaceAfter=8,leftIndent=10,rightIndent=8))
styles.add(ParagraphStyle(name='CellX',fontName='Helvetica',fontSize=8.6,leading=11.7,textColor=INK))
story=[]
def p(t,style='BodyX'):story.append(Paragraph(t,styles[style]))
def h(t):p(t,'HeadX')
def page():story.append(PageBreak())
def table(headers,rows,widths):
 data=[[Paragraph(html.escape(str(x)),styles['CellX']) for x in headers]]+[[Paragraph(html.escape(str(x)),styles['CellX']) for x in row] for row in rows]
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),1,BLUE),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D7E1EC')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
 story.append(t);story.append(Spacer(1,12))

p('GROUNDED DI OA','HeadX')
p('Anthropic hardware demo:<br/>what the fast screens establish','TitleX')
p('Fable 5.2 / Mythos 5.2 launch audit<br/>Prepared for Mark S. Weinstein | November 9, 2026','SubX')
p('<b>Verdict: credible prototype engineering, incomplete public verification.</b> The recovered material supports a meaningful carrier-board design and integration effort. It does not independently establish a fully functioning voice-assistant pipeline, the complete intervention history, or product-level electrical and reliability performance.')
table(['Question','Finding'],[
('Which model?','The hardware work is attributed to Fable 5.2. Mythos appears in the broader launch framing. [V1, A2]'),
('What was designed?','A custom carrier and enclosure around an existing Raspberry Pi CM5, integrated with existing HAOS and radio firmware. [V1, R1]'),
('What does the final software screen prove?','A displayed image-builder dry run and checksum operations. It is not a recorded hardware acceptance test. [V1]'),
('Is extra user context possible?','R13 attributes a second enclosure to the user; this is absent from the shown opening paragraph. Provenance unresolved. [V1]'),
('Were failures or deception established?','No. Missing evidence and ambiguous provenance are not proof that the devices failed or that the edit was deceptive.')],[147,357])
p('Confidence is high for the readable frame observations and cited component specifications. Prototype functionality remains an attributed report, not a result reproduced in this audit. Engineering concerns below are explicitly conditional.','SmallX')

page();h('1. Recovering the actual request')
p('The one-paragraph description is a detailed requirements brief. Its length does not make the resulting engineering trivial; it does mean the demo begins with far more direction than an unspecified request to invent a new device.')
p(html.escape(PROMPT),'BodyX')
p('Original video: approximately 6.5-9.2 seconds. E01 is a readable freeze frame. Apostrophes and line breaks are normalized; the literal ellipsis after mechanical outline is retained.','SmallX')
h('What the model adds')
p('The next screen says it will write a specification and design against it, followed by a 324-line spec creation indicator. The visible purpose section adds four USB 2.0 host ports, Gigabit Ethernet, an embedded Zigbee/Thread radio, on-board audio, microSD boot, and the existing Home Assistant Assist pipeline. Only a fraction of the specification scrolls past the camera. [V1]')
p('The prompt asks for a speaker header, so the absence of a speaker in an enclosure shot would not itself show noncompliance. The word ISO is used casually in the request; delivering a bootable raw .img.xz for an SD card would be technically appropriate. Neither is a valid gotcha.')

page();h('2. The requirements table and its provenance')
table(['ID','Recovered requirement, shortened','Displayed source'],[(n,t,s) for n,t,s in REQS],[35,357,112])
p('<b>Specific provenance issue:</b> R13 requests a second SendCutSend-compatible enclosure, while the opening prompt requests a 3D-printed enclosure. R14 also goes beyond the opening paragraph in specificity. Possible explanations include later user messages, earlier project context, an assembled demonstration, or erroneous source labels. The film alone does not distinguish them. Publish the full session before claiming an intervention count of one. [V1]','SmallX')

page();h('3. Existing platform, substantial custom integration')
p('<b>The recovered architecture selects CM5 Lite wireless</b>, with a CM4Socket registry module and a TPS56637 registry reference design plus layout fragment. These references identify pre-existing design resources. They do not reveal their contents, how much layout was reused, or who authored them. [V1]')
p('CM5 already supplies the processor, memory and core platform. Building a carrier can still require difficult power, connector, audio, USB, RF, layout and enclosure work. The defensible accomplishment is rapid customized hardware integration and manufacturing preparation. This evidence does not establish new processor architecture or a computer platform designed without existing modules. [R1, V1]')
h('Compatibility is plausible, but must be shown')
p('Raspberry Pi documents differences between CM4 and CM5 pin functions and power needs. A common socket does not certify every carrier as interchangeable. For this design, verify only the pins and interfaces actually used, plus boot settings and both module variants. The visible USB hub is USB2514B, consistent with four USB 2.0 ports. USB 2.0 is appropriate for many radio peripherals; USB 3.0 was not demanded by the prompt. [R2, V1]')
p('Home Assistant already supports a compute-module carrier approach, including Yellow with CM5. It also provides an Anthropic conversation integration, with STT and TTS configured separately. The hub therefore combines established hardware and software building blocks. General support for the SoC does not by itself validate a custom carrier, its audio configuration or update behavior. [H1-H3]')
h('A measurable positive')
p('The visible power plan includes negotiation gating, undervoltage lockout, bulk-capacitance limits, a fault indicator, and a buck converter mode chosen for audio use. These are concrete engineering decisions. Their presence deserves credit even though measurements are still needed. [V1]')

page();h('4. The final software screen: preparation versus operation')
p('<b>At approximately 40.5-41.5 seconds the command explicitly contains:</b>','BodyX')
p('uv run image/build-image.py --board cm5 ...<br/>--radio-firmware --dry-run','QuoteX')
p('The output identifies upstream Home Assistant OS 18.3, a boot partition, patched configuration files, staged radio firmware, an image byte count, a partially visible hash and a manifest. A later command checks firmware files against SHA-256 sums. Two complete visible result lines say OK for the Zigbee image and bootloader; the OpenThread line extends beyond the right edge. [V1]')
table(['Observed','What follows','What does not follow'],[
('Dry run','The displayed preparation path ran far enough to report parsed and patched image data.','No shown SD write, boot, successful update or hardware behavior.'),
('Checksum results','Displayed local files matched the displayed checksum list.','No proof of correct pin mapping, radio flash, RF operation, trust in the checksum source or complete assistant behavior.'),
('Upstream HAOS and radio files','The workflow integrates existing artifacts.','The model did not thereby author those upstream systems or binaries.'),
('Physical enclosure and board imagery','A constructed prototype is presented.','The imagery alone does not exercise each required interface or a full voice round trip.')],[103,184,217])
p('<b>Required end-to-end observation:</b> flash the retained artifact; cold boot this board; identify the software and hardware versions; capture a spoken request on its microphones; show the selected conversation service receive it; play the response through the intended speaker; exercise peripherals; and retain the corresponding logs. Network activity lights and source-code output cannot substitute for this sequence.')
p('The code fragment shown is not enough to independently inspect the image builder, its checksum trust root, its exact dry-run semantics or its updater. The audit does not infer unseen implementations or call the displayed outputs fabricated.','SmallX')

page();h('5. Engineering checks from the recovered specification')
h('Power budget: the regulator rating is not the system budget')
p('The plan uses a 9-20 V, 3 A PD sink and a 6 A, 5.1 V buck. Infineon confirms negotiation-based gating; TI confirms the converter family and FCCM mode. Raspberry Pi confirms that its named 27 W supply offers 9 V / 3 A. The basic topology is plausible. [I1, T1, R3]')
p('But 5.1 V x 6 A = 30.6 W, which exceeds a 27 W source even before losses. At an illustrative 90% conversion efficiency, 27 W yields about 24.3 W, or 4.76 A at 5.1 V. This does not prove a failure: the device may never need 6 A. It means the rating cannot establish worst-case headroom.')
p('A load illustration using the CM5 datasheet allowance of 5 V at up to 2.5 A (12.5 W) and four USB ports each drawing 0.5 A at 5 V (10 W) leaves about 1.8 W after the assumed conversion loss for audio, radio and other loads. Actual current limits, efficiencies, simultaneous loads and thermal margins are unknown. Request a signed-off budget and load-transient captures. [R2; auditor calculation]')
h('Protection: a specific concern to resolve on the bench')
p('The named SMBJ22A has a 22 V standoff rating. That is not a 22 V clamp: Diodes lists a maximum clamp of 35.5 V at its specified peak pulse current. The DMP3018SFV is rated at 30 V magnitude drain-source, the BCR VBUS input at 30 V absolute maximum, and the TPS56637 VIN at 32 V absolute maximum. [D1-D2, I1, T1]')
p('<b>Conditional concern, not a confirmed defect:</b> transient coordination needs checking. Actual device stresses depend on the exact BOM vendor, circuit topology, current waveform, layout inductance, gate action and avalanche/energy limits. A surge case can expose different parts to different voltages. Do not certify protection merely by recognizing a TVS symbol; do not declare the board unsafe from this comparison alone.')
h('USB signal integrity')
p('Length matching is useful, but it cannot establish controlled impedance, return-path continuity, eye margin or immunity to an adjacent clock. Raspberry Pi specifies 90-ohm differential USB routing and a host-mode overlay for the CM5 USB 2.0 port. The final native PCB, stackup, overlay and measurements are needed. [R2]')
p('The microphone-port argument is also plausible as a first approximation: using c = 343 m/s and f = c/(4L), 25 mm gives 3.43 kHz and 10 mm gives 8.58 kHz. Geometry and end corrections matter. A model calculation is useful design reasoning, but does not replace measured acoustic response. [A1; auditor calculation]','SmallX')

page();h('6. Prototype evidence, benchmarks and attribution')
p('Anthropic discloses that the devices remain prototypes without electrical validation, antenna tuning, thermal testing or certification, and were not designed for mass production. Diode engineers physically built and tested them. The companies have a commercial relationship. The article also describes Diode tooling and occasional human directives. These disclosures materially narrow the social post, but also make a deliberate-concealment accusation unsupported. [A1]')
p('Manufacturing-rule clearance answers whether a factory can fabricate a geometry. It does not establish system electrical performance. A successful prototype is a useful milestone; production yield, thermal margin, EMC, audio quality, field reliability, update recovery and complete requirements coverage remain separate questions.')
h('The 83.5 benchmark number has a defined, narrower meaning')
p('The system card reports a mean partial-credit score on 100 BenchCAD Core reconstruction problems. The with-tools setting supplies shell, editor and image zoom, clears thinking blocks, and imposes no limit on rounds or total tokens; the no-tools setting allows up to 60 rounds and 500,000 output tokens. Reported score plots average five runs with confidence intervals. [A3]')
p('That is stronger methodology than a single unexplained score. It still is not an 83.5% chance of delivering a working manufactured device, and it does not independently certify these three prototypes. The public benchmark includes geometry tasks and PCB-photo-to-schematic reconstruction, not a comprehensive consumer-product qualification. The exact harness setting must accompany comparisons. [B1]')
h('What remains attributed rather than reproduced')
p('The under-one-day manufacturing-readiness claim and the claim of no electrical modifications are reports from the project participants. This audit has no native project history, factory package, build traveler or independent test record to establish them. The three showcased successes do not reveal the denominator of attempts, project selection, reset policy, total compute or all engineer interventions. [A2; auditor assessment]')
p('The pacing clearly makes normal reading difficult. A 4K original is nevertheless publicly available, and freeze frames recover the key text. Neither editing speed nor absent materials establishes motive. A rigorous critique should request the missing record and preserve the narrower accomplishment supported by the existing evidence.')

page();h('7. Evidence needed to close the audit')
table(['Unresolved issue','Concrete record that would resolve it'],[
('Prompt and intervention provenance','Full timestamped messages; project/system instructions; tools and component registries; all user edits; the origin of R13 and R14; engineer time.'),
('Design reproducibility','Native schematics and PCB; stackup and impedance targets; BOM with exact manufacturers; library versions; enclosure source; ERC/DRC/DFM reports and waivers.'),
('Manufacturing chain','Retained submitted files with hashes; factory receiving record; substitutions; as-built revision; any rework, assembly or test modifications.'),
('Software chain','Image builder source; pinned upstream artifacts; independent checksum/signature source; final saved image/hash; flash and boot logs; update and recovery results.'),
('Working assistant','An uncut version-identified voice round trip plus test coverage for radios, USB, storage, Ethernet, Wi-Fi, Bluetooth, mute and speaker.'),
('Electrical performance','Worst-case power budget; load steps; supply ripple; thermal measurements; transient protection; USB/Ethernet integrity; radio and acoustic measurements.'),
('General capability','All selected and rejected tasks, attempts and resets; model/tool versions; tokens and elapsed time; independent replication across devices.')],[119,385])
h('Disposition')
p('<b>Supported:</b> a detailed model-led design workflow is presented, with a plausible CM5-based custom carrier and useful engineering choices.<br/><b>Reported:</b> three working prototypes, rapid design completion and no electrical rework.<br/><b>Unverified here:</b> complete end-to-end functionality, sole-prompt provenance, reproducibility and broader reliability.<br/><b>Not established:</b> fabrication, deception, a confirmed electrical defect, or evidence that the model did no meaningful design work.')
p('This is an evidence audit prepared with ChatGPT at the user\'s request. No physical unit was inspected, no circuit simulation or electrical bench test was run, and the supplied Grounded DI runtime was not executed as an independent verifier. Brand wording does not change those limits.','SmallX')

page();h('8. Method, custody and source register')
p('The supplied phone recording is 512 x 1112, about 50.95 seconds, with 1,528 video frames. It includes replay/scrubbing and phone UI, so its time is not a clean source-video clock. I located the matching original through the official post: 3840 x 2160, 30 fps, 1,430 video frames, 47.6667 seconds of video. Its container is 47.7227 seconds including audio.','SmallX')
p('All original video frames were decoded to a frame-digest record. Visual review used 2 fps samples across the clip and 10 fps samples during the fast specification scroll, with OCR and manual comparison of decisive text. This is targeted frame-level review, not a claim to have reconstructed every source-file line. Motion blur and source composition clipping remain. The transcript marks omissions. The quarter-speed copy is 1080p, silent, approximately 190.53 seconds; it adds viewing time and does not restore missing original events.','SmallX')
p('The packet contains a timestamped transcript, clean extracted frames, a finding ledger, source links and SHA-256 records. Phone notifications and unrelated phone UI are excluded. Evidence hashes identify bytes retained for this audit; they are not an independent certificate of the events shown. Sources accessed during November 9-10, 2026; audit dated November 9 in the user\'s timezone.','SmallX')
for index,(ident,title,url,notes) in enumerate(SOURCES):
 if index==6:
  page();h('Source register (continued)')
 p(f'<b>[{ident}] {html.escape(title)}</b><br/><link href="{html.escape(url,quote=True)}" color="#1458A6">{html.escape(url)}</link><br/>{html.escape(notes)}','SmallX')

def footer(c,doc):
 c.setStrokeColor(colors.HexColor('#C8D6E6'));c.line(54,44,558,44)
 c.setFont('Helvetica',8);c.setFillColor(MUTED);c.drawString(54,31,'GROUNDED DI OA | ANTHROPIC HARDWARE AUDIT | 2026-11-09')
 c.drawRightString(558,31,str(doc.page))
doc=SimpleDocTemplate(str(OUT/'Grounded_DI_OA_Anthropic_Hardware_Audit_2026-11-09.pdf'),pagesize=(612,792),rightMargin=54,leftMargin=54,topMargin=47,bottomMargin=58,title='Grounded DI OA - Anthropic Hardware Evidence Audit',author='Prepared for Mark S. Weinstein; evidence analysis by ChatGPT')
doc.build(story,onFirstPage=footer,onLaterPages=footer)

ledger=[
 {'id':'F01','status':'observed','finding':'Fable 5.2 attributed to hardware demo','source':'V1,A2'},
 {'id':'F02','status':'observed','finding':'CM5 Lite architecture and registry modules/layout resources','source':'V1','times_original_s':[10.3,12.2]},
 {'id':'F03','status':'observed','finding':'R13 second SendCutSend enclosure tagged user, absent opening paragraph','source':'V1','times_original_s':[9.9,10.3],'limit':'Origin unresolved; not proof of omitted human prompt.'},
 {'id':'F04','status':'observed','finding':'Image builder invoked with --dry-run','source':'V1','times_original_s':[40.5,41.5]},
 {'id':'F05','status':'observed','finding':'Checksum command and two complete OK result lines; third line clipped','source':'V1','times_original_s':[41.0,42.0]},
 {'id':'F06','status':'unverified','finding':'Complete hub voice-assistant round trip','source':'V1','limit':'Absent from reviewed demo; not evidence it never occurred.'},
 {'id':'F07','status':'conditional concern','finding':'Power budget at 27 W requires actual load/efficiency accounting','source':'V1,R2,R3,T1','calculation':'27 W * 0.90 - 12.5 W - 10 W = 1.8 W illustrative remainder'},
 {'id':'F08','status':'conditional concern','finding':'TVS clamping and component voltage ratings require transient coordination','source':'V1,I1,T1,D1,D2','limit':'Not a confirmed defect; exact BOM and waveform unavailable.'},
 {'id':'F09','status':'disclosed limitation','finding':'Prototypes lack electrical validation, antenna tuning, thermal testing and certification','source':'A1'},
 {'id':'F10','status':'method verified from source','finding':'BenchCAD 83.5 is partial-credit mean; with-tools setting has no round/token limit','source':'A3,B1','limit':'Benchmark not rerun in this audit.'}]
(OUT/'Finding_Ledger.json').write_text(json.dumps(ledger,indent=2))
ocr=[]
for f in sorted((ROOT/'audit_work/original_ocr').glob('*.txt')):
 ocr.append('RAW OCR / '+f.name+' / UNCORRECTED, MAY BE WRONG\n'+f.read_text())
(OUT/'Raw_OCR_Uncorrected.txt').write_text('\n\n'.join(ocr))
shutil.copy(ROOT/'audit_work/original_frame_md5.txt',OUT/'Original_Video_Frame_Digests.txt')
shutil.copy(ROOT/'audit_work/build_audit.py',OUT/'Rebuild_Audit.py')
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 return h.hexdigest()
inputs=[]
for p in [ROOT/'upload/ScreenRecording_11-09-2026 22-43-40_1.mp4',ROOT/'upload/IMG_5977(2).png',ROOT/'audit_work/anthropic_hub_original_4k.mp4',ROOT/'audit_work/fable_mythos_system_card.pdf']:
 inputs.append({'file':p.name,'bytes':p.stat().st_size,'sha256':sha(p)})
(OUT/'Input_Evidence_Hashes.json').write_text(json.dumps({'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'inputs':inputs,'original_post':SOURCES[0][2],'original_video_url':json.load(open(ROOT/'audit_work/tweet.json'))['mediaDetails'][0]['video_info']['variants'][-1]['url']},indent=2))
(OUT/'README.txt').write_text('Grounded DI OA - Anthropic hardware audit\nStart with the PDF. See Recovered_Text_Timestamped.txt for the recoverable screen text.\nAll evidence timestamps refer to the original video. The quarter-speed copy is silent.\nClean evidence frames are included; source files and engineering tests are not.\nThis packet does not contain the supplied phone recording, original 4K video, or full third-party system card; their hashes and source references are retained.\nOriginal_Video_Frame_Digests.txt records decoded frame digests.\nRebuild_Audit.py is the authoring script; rebuilding also requires the retained scratch source inputs listed in the script, so the packet alone is not a fully self-contained rebuild environment.\n')
files=sorted(p for p in OUT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt')
(OUT/'SHA256SUMS.txt').write_text('\n'.join(sha(p)+'  '+str(p.relative_to(OUT)) for p in files)+'\n')
z=OUT.parent/'Grounded_DI_OA_Anthropic_Hardware_Evidence_Packet_2026-11-09.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
 for p in sorted(OUT.rglob('*')):
  if p.is_file():f.write(p,arcname='Anthropic_Hardware_Audit/'+str(p.relative_to(OUT)))
print(json.dumps({'pdf':str(OUT/'Grounded_DI_OA_Anthropic_Hardware_Audit_2026-11-09.pdf'),'zip':str(z),'prompt_words':len(PROMPT.split()),'packet_bytes':z.stat().st_size}))
