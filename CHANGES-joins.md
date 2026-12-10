# Joins pass, Dec 10: one line per icon

Every place where strokes meet, touch, cross or nearly touch was checked in all 605 icons, outline and filled, at 1.25, 1.5 and 2, on 7.5x renders. A stroke that meets another now ends exactly on its centerline, curves meet lines tangentially, separate parts keep at least 3 units of space, and filled knock-outs either cut cleanly through an edge or keep a solid margin.

Shared parts fixed for every icon that uses them:
- Document fold: the outline fold now ends exactly on both body corners (it stopped 0.5 short); the filled fold cut runs through both edges, so no hairline bridges remain.
- Folder tab: the slanted tab line is now tangent to its curves (removed 1.36° kinks).
- Cloud: rebuilt from exact arcs that meet at computed points, with both side lobes tangent to the flat base (removed 1.8–2.3° kinks and a tiny stub).
- Person helper: head moved up 0.25 so the head-to-shoulder gap is 3, matching user.
- hard-drive (filled): the divider cut was restored. database-backup, database-search, database-zap (filled): band cuts now match database.

## core

# Round 4 joins pass: a_core (22) + b_interface (79) = 101 icons

Tools: joins.py before/after (/tmp/rv4_core/joins_before.txt, joins_after.txt), zoom.py sheets for both modules
read before and after (/tmp/rv4_core/z-*.png), 300px close-ups for bell-off / eye-off / pencil, plus a
centerline-gap scan (/tmp/rv4_core/gaps.py: every pair of separate strokes closer than 3) and exact
tangent / ring-intersection maths for each fix. review.py on both modules: no "!!" lines.
Result: 85 verified, 16 fixed.

## a_core
home - verified: door ends land on the bottom edge centerline (straight part), filled door hole runs right through
search - fixed: handle start moved onto the ring at the exact 45 deg point (15.80, was (16,16) 0.28 short); handle axis through the lens centre
heart - verified: one closed path, top cusp and bottom tip are deliberate corners
star - verified: one closed rpoly, all fillets tangent
bell - verified: knob ends exactly on the dome; the near-over hint is the knob's free top end (deliberate 1.75 stub); clapper 3 clear of the rim
user - fixed: head moved up 0.25 (cy 7.25): head-to-shoulders gap was 2.75 (0.75 white at 2, thin-gap hint), now 3.0; bbox now centred (see report: _shared person() needs the same)
users - fixed: back shoulder arc start put exactly on its circle (18.25,15.217) so it meets V20.5 tangentially (was a 0.2 deg break); head/body gaps 3.5+, back head arc 3.6 clear
settings - verified: one closed gear path, hole concentric
menu - verified: three separate bars, equal gaps
x - verified: clean 90 deg crossing at the centre
check - verified: one polyline corner
plus - verified: clean crossing at the centre
minus - verified
info - verified: dot-to-stem gap 3.25 (reference for the !/?/i family)
help-circle - fixed: dot 17.25 -> 17.5; hook end to dot was 3.0 with the larger dot (0.6 white at 2, thin-gap/thin-ink hint), now 3.25 like info and alert-triangle
alert-triangle - verified: stem/dot gap 3.25, mark centred
check-circle - verified: tick knock-out clear of the ring
x-circle - verified
arrow-right - verified: shaft end = head tip, one join
chevron-right - verified
refresh-cw - verified: head tip at the arc end, head on the arc tangent
download - verified: shaft end = head tip; tray is one path with tangent fillets; head 5 clear of tray

## b_interface
plus-circle - verified
minus-circle - verified
alert-circle - fixed: mark is now the exact flip of info's (stem 7.5-13, dot 16.25): dot gap was 3.75 vs 3.25 everywhere else
alert-octagon - fixed: same mark as alert-circle (gap 3.25)
check-square - verified
x-square - verified
plus-square - verified
minus-square - verified
square - verified
circle - verified
triangle - verified: one closed rpoly
hexagon - verified: one closed rpoly
more-horizontal - verified
more-vertical - verified
grid - verified: dividers end on the frame centerline (straight parts); filled knock-outs stop with a 1.75 solid margin
layout-grid - verified
list - verified
list-checks - verified: ticks are single polylines; lines 3.5 clear
list-ordered - verified: the near-over hint is the 2's free base end near its own diagonal (deliberate glyph shape); arc-to-curve joint tangent
layout-sidebar - verified: divider on frame centerline, filled knock-out margin 1.75
layout-dashboard - verified
layout-columns - verified
layout-rows - verified
filter - verified: one closed rpoly
sliders-horizontal - verified: track ends exactly on the knob rings
sliders-vertical - verified (exact rotation)
toggle-left - verified: knob concentric with the end cap
toggle-right - verified
eye - verified: corners at the eye tips deliberate, pupil centred
eye-off - verified: slash gap meets the body and pupil hole at >= 45 deg, no slivers; standard slash 3-21
zoom-in - fixed: handle start on the ring (same as search)
zoom-out - fixed: handle start on the ring (same as search)
maximize - verified: each corner one rpoly
minimize - verified: each corner one rpoly
external-link - verified: shaft end = head corner; box ends 5.66 from the arrow on both sides; filled channel clean
link - verified: bar 3.5 clear of both links
unlink - verified: break ticks 3.36 clear of the link ends
log-in - verified: shaft end = head tip
log-out - verified
power - verified: stem 4.5 clear of the arc ends
trash - verified: body and handle end exactly on the lid centerline; near-over hints are the lid's deliberate 2-unit overhangs
pencil - fixed: filled ferrule knock-out now runs right through the body (.k.fo 7.5-16.5) - its round caps ended exactly on the outer edge, leaving needle wedges at 2; outline band unchanged (ends on the edges)
copy - verified: back sheet ends exactly 3 from the front sheet on both sides
clipboard - verified: body ends land on the clip's side centerlines
clipboard-check - verified
bookmark - verified
bookmark-check - verified
flag - verified: closing edge coincides with the pole; wave corners deliberate; top/bottom waves parallel
tag - verified: hole 3 clear of both edges
pin - verified: needle T-joins the head base in its straight part
share - verified: shaft end = head tip; head legs 3 above the box ends; filled channel clean
share-nodes - fixed: spokes now end exactly on the node rings (r 2.75, were stopping at 3, 0.25 short)
upload - verified
refresh-ccw - verified
rotate-cw - verified
rotate-ccw - verified
undo - verified: path start = head tip, arc tangent to both lines
redo - verified
loader - verified
history - verified: hand pivot exactly at the arc centre
bell-off - fixed: filled body uses a straight right wall (.fo) so the slash gap no longer leaves a needle along the flare or a speck of the rim corner at 1.25; outline unchanged. Remaining thin-ink hints are the three clean 45 deg corners where the standard slash crosses the wall/rim (inherent, judged by eye); near-over = bell knob
bell-ring - verified: ring arcs 3 clear; near-over = bell knob (deliberate)
star-half - verified: solid half seam at the centre is deliberate
thumbs-up - fixed: thumb sides now tangent to the r2.25 tip (centre 12,4.75; tangent points 9.942,3.841 and 14.212,5.16) - were 2.6 and 4.4 deg breaks
thumbs-down - fixed: flip of the corrected thumbs-up
smile - verified
frown - verified
sparkles - verified: sharp sparkle points deliberate
zap - verified: one closed rpoly
award - fixed: outline ribbon legs extended along their own lines to end exactly on the medal ring (were 0.32 short); filled keeps the on-grid seam (hidden under the medal gap)
trophy - verified: handles end on the cup sides, stem on the cup bottom and base top centerlines
crown - verified
gift - verified: box ends on the lid edge at the fillet tangent point; ribbon crosses cleanly; filled knock-out runs through
rocket - fixed: exhaust moved to 20.25-22.25 (gap to the body 2.4 -> 3.1 after the 0.96 scale, thin-gap at 2); window now a true circle at its transformed centre (the rotated two-arc circle had a 1.7 deg seam), r 1.75 at y 10.5 so it is 3.0 clear of the nose (was 2.68)
target - verified: rings concentric, gaps 4/4
lightbulb - fixed: neck curves now meet the bulb tangentially at its exact 135/45 deg points (centre 12,9.5) - were 9.3 deg kinks; filament stays concentric
puzzle - verified: fillets computed tangent
command - verified: loops tangent to the bars
circle-dot - verified

## arrows

# Round 4 join log: c_arrows (53) + d_comms (45) - "arrows"

Final joins.py: 98 icons, 91 without hints. The 7 hints left are deliberate, and each icon's line
says why: arrow-circle-* x4, compass, locate, languages.
review.py prints no "!!" lines for either module. Every icon was checked at 300 px in all six tiles
(outline and filled at 1.25 / 1.5 / 2).
Exact join points are computed with `_hit()` in d_comms. It finds where a line meets another
element's flattened centerline, to 0.001.

## c_arrows
arrow-left - verified: the shaft ends exactly at the head tip; the legs share the tip; clean at all widths
arrow-up - verified: shaft-to-head join is exact at the tip
arrow-down - verified: shaft-to-head join is exact at the tip
arrow-up-right - verified: the diagonal shaft ends at the corner vertex; legs are axis-aligned at 45 deg
arrow-up-left - verified: same construction as arrow-up-right, mirrored
arrow-down-right - verified: same construction, mirrored
arrow-down-left - verified: same construction, mirrored
chevron-left - verified: one polyline, round join
chevron-up - verified
chevron-down - verified
chevrons-right - verified: the two chevrons are 4.5 apart (clear white at width 2)
chevrons-left - verified
chevrons-up - verified
chevrons-down - verified
chevrons-up-down - verified: the two chevrons are well separated
chevron-first - verified: bar and chevron are separate, with a gap of at least 3
chevron-last - verified
caret-down - verified: closed, filleted triangle (Z, no doubled start)
caret-up - verified
caret-left - verified
caret-right - verified
arrow-left-right - verified: one shaft ends exactly at both head tips
arrow-up-down - verified
arrows-swap - verified: each shaft ends at its own head tip; the two arrows are 6 apart
arrow-circle-right - verified: shaft ends at the head tip. Kept the filled thin-ink hint: it is the natural 45 deg ink crotch between the knocked-out shaft and the head legs, the mirror of the outline's white crotch, and clean at 300 px
arrow-circle-left - verified: same as arrow-circle-right
arrow-circle-up - verified: same as arrow-circle-right
arrow-circle-down - verified: same as arrow-circle-right
corner-down-right - verified: the bend is a tangent arc and the shaft ends at the head tip
corner-down-left - verified
corner-up-right - verified
corner-up-left - verified
move - verified: the two crossing shafts are clean and each ends at its head tip
shuffle - fixed: the cross-over gap went from 2.75 to 3.25, so B's broken ends now stop 3.09 (centerline) from A (was 2.62, a hairline at width 2)
repeat - verified: tangent bends; the shafts end at the head tips
repeat-once - verified: the "1" sits clear of both loops
arrow-big-up - verified: one closed filleted outline
arrow-big-down - verified
arrow-up-to-line - verified: the head tip is 3 below the bar
arrow-down-to-line - verified
arrow-left-to-line - verified
arrow-right-to-line - verified
trending-up - verified: one polyline; the head shares the end vertex
trending-down - verified
navigation - verified: closed filleted kite
navigation-north - verified
compass - verified. Kept the filled thin-ink hint: the north needle's 40 deg tip is drawn sharp on purpose
locate - verified: the ticks start exactly on the r7.5 ring. The near-over 2.50 hint is a false positive at the 2.5 boundary: it is the tick's own length
crosshair - verified: the ticks start exactly on the ring
merge - verified: tangential Y join; the white crotch is a 62-76 deg V, clean
split - verified: same construction as merge
sort-asc - verified: the arrow shaft ends at the head tip; the bars are clear of it
sort-desc - verified

## d_comms
mail - fixed: the filled body is a closed shape; the flap vertex was raised 13.5 -> 12.75 (factor 0.55) so the flap knock-out keeps a margin of 1 or more to badge cuts; the outline flap lands exactly on the side walls (the old forced 0.3 inset was dropped)
mail-open - fixed: the flap ends are computed onto the body's r2 corners (they were near, not on, the centerline)
mails - fixed: shares mail's flap (new vertex, ends exactly on the walls)
mail-check - fixed: the filled body is trimmed on a circle of radius sqrt(41) around the badge (a closed .f shape with round corners) instead of a large .G gap that left slivers on the rounded body edges and merged with the flap slot; the outline ends lie exactly on that circle
mail-plus - fixed: same as mail-check
inbox - fixed: the tray ends are computed onto the body's r1.5 side corners (they were 0.017 outside the centerline)
send - fixed: outline fold starts exactly on the rounded notch; filled fold is a slit that runs cleanly out through the notch
paperclip - verified: one continuous path with concentric bends
message-circle - verified: the tail corners (about 33 deg) are deliberate sharp-ish tail points, filleted
message-square - verified
messages - verified: the back bubble stops 3 from the front bubble
message-dots - verified: the dots are clear of the frame
message-plus - verified
phone - fixed: the handset is now one explicit path instead of a union: the pads' outer sides run tangent into the outer arc, and the pads' r2 inner corners meet the inner R10.25 arc at computed points (8.116, 8.716) and its mirror
phone-call - fixed: new handset; the waves are clear of it
phone-incoming - fixed: new handset
phone-outgoing - fixed: new handset
phone-missed - fixed: new handset
phone-off - fixed: new handset; the slash cut is unchanged and clean
voicemail - verified: the bar is tangent to the bottoms of both rings
megaphone - fixed: in outline, the handle's right side runs on up as the box/cone divider in one stroke, ending exactly on the horn's top edge (it was a separate floating line); filled keeps a divider slot
rss - verified: the arcs are concentric with the dot
broadcast - verified: the arcs are concentric
reply - verified: the bend is tangent; the shaft ends at the head tip
reply-all - verified: the second head is parallel and 3.5 away
forward - verified
at-sign - fixed: stem, hook and outer ring are one path meeting end to end at (21,12) (they were two strokes butting). The tangent stem-to-hook join is deliberate
hash - verified: the crossings are clean at about 80 deg
quote - verified: closed filleted shapes
languages - fixed: the A's crossbar ends are computed onto the A's legs (they were short). Kept the near-over 2.00 hint at (13,5.5): the top bar overhangs the stroke start by 2 on purpose
contact-book - verified: the tabs end exactly on the frame centerline; head-to-shoulder gap is 3
id-badge - fixed: slot, head and shoulders are re-spaced so each is 3 (centerline) from the next and from the frame (the head-to-shoulder gap was 2.25)
user-plus - fixed: the head is 3 above the shoulders (was 2.34); the shoulder stops on a circle of radius sqrt(41) around the badge (outline end exactly on it, filled cut along it), which replaces the .G gap slivers
user-minus - fixed: same as user-plus
user-check - fixed: same as user-plus
user-x - fixed: same as user-plus
user-search - fixed: the handle starts exactly on the lens ring (was 0.33 short); the shoulder stops on a circle of 5.5 around the lens; the lens is now .f (no .F gap)
user-circle - verified: the shoulder ends land exactly on the ring
user-square - verified: the shoulder ends land exactly on the frame
user-group - fixed: every head is 3 (centerline) above its shoulders (all were 2.75); the side heads are 3.05 from the front head (were 2.61); the front shoulders are a clean arc-line-arc with no zero-length stubs
baby - fixed: the curl is a vertical stem plus an r1.25 hook whose end is 3.09 from the face (it was 1.71, a near-touch)
hand-wave - fixed: the fingers are round-topped with square bottoms buried in the palm (removes the union hairline holes and stubs at the wall bottoms); the thumb is at 45 deg, 2.5*sqrt2 wide, so its lower edge is collinear with the palm diagonal (removes the 5.7 deg kink)
handshake - fixed: the knuckle is a true r2 fillet tangent to both top edges (was a 7.3 deg kink); the third finger separator is dropped in outline, where it ran only 1.25-1.77 below the top edge, near-parallel; filled keeps that slot because it has a solid margin there
heart-handshake - fixed: the clasp is rebuilt with exact geometry: the arms start exactly on the heart edge; the loops are exact r1.6 semicircles or quarter turns (they had 2.8 deg kinks); the right arm stops 3 from the notch (was 2.31); the left hand curls a quarter turn, and the thumb loop is moved 0.6 up-right, so every free end is 3 or more from other strokes (they were 1.47 / 2.31 / 2.43)
party-popper - fixed: in outline, the band's ends are computed onto the cone's sides; in filled, the band knock-out runs out through both sides (a clean full-width cut, was a stub)

## media

# Round 4 joins pass: e_media (46) + f_files (63) = 109 icons

Tools: joins.py before/after (/tmp/rv4_media/joins0.txt: 59/109 clean; joins1.txt: 76/109 clean), zoom.py
sheets for both modules read before (/tmp/rv4_media/z0-*.png) and after (/tmp/rv4_media/zf-*.png), 300px
close-ups (/tmp/rv4_media/bin/crop.py) for every fixed join, and exact tangent / intersection maths for each fix.
All tools were run through /tmp/rv4_media/bin/run.py, which loads only e_media + f_files (d_comms.py was
mid-edit by another agent and raised NameError on import). review.py on both modules: no "!!" lines.
audit.py --all before/after: no new off-centre flags. Small centre moves are listed on the icons concerned.
Result: 73 verified, 36 fixed (e_media 35 verified / 11 fixed; f_files 38 verified / 25 fixed).

Hint conventions left on purpose (family-consistent, judged by eye at 7.5x):
- Off-slash icons (mic-off, camera-off, video-off) follow the pack convention `line(3,3,21,21).G.fo` plus a slash.
  Where the slash gap cuts a straight wall, the filled corner is a clean 45 deg tip (thin-ink in filled).
  This is the same as b_interface bell-off.
- Chevron crotch wedges in filled (screen-share, file-down, camera-flip heads) are the same as the c_arrows heads.
- Dog-ear 45 deg tips in filled (files, sticky-note) are the fold triangle's own corner.
- All 15 file-* icons and folder/folder-plus/folder-minus/folder-check/folders keep _shared hints
  (doc() fold near-short 0.35 plus hairline bridges in filled; FOLDER tab kink 1.36/1.38). These are reported, not edited.

## e_media
play - verified: one closed rpoly, all fillets tangent
pause - verified: two separate bars, gap 4
stop - verified: single rounded square
play-circle - verified: triangle 3+ clear of the ring at every width; filled knock-out keeps >= 1.5 margin
pause-circle - verified: bars 3+ clear of the ring; filled slots keep solid margin
stop-circle - verified: square 3+ clear of the ring
skip-forward - verified: bar 4 clear of the triangle tip
skip-back - verified: mirror of skip-forward
fast-forward - verified: second triangle's back meets the first triangle's tip on its centerline (shared vertex, one path each)
rewind - verified: mirror of fast-forward
volume - verified: one closed speaker path, tangent fillets
volume-low - verified: wave 3+ clear of the speaker
volume-high - verified: waves 4.5 apart, concentric (same centre)
volume-x - verified: x strokes cross at 90 deg, 3+ clear of the speaker
mic - verified: stem ends exactly on the cradle arc's bottom centerline; cradle 3.5 clear of the capsule
mic-off - fixed: the capsule is now trimmed at the slash (outline path ends 1.5w-clear of the slash). Filled uses a capsule with a straight right wall (as in bell-off), so the slash gap leaves a clean 45 deg tip and not a sliver of the round end. Hint left: 45 deg filled tip (slash convention).
headphones - verified: cups' tops land on the band's centerline ends (tangent continuation)
headset - verified: boom lands on the right cup's centerline; mic dot is a separate solid
speaker - verified: woofer/tweeter concentric on x 12, 3+ clear of the body
music - verified: stems end on the beam's centerline; heads tangent to the stems
music-note - verified: flag joins the stem top as one path
disc - verified: highlight arc concentric with the disc, 3+ clear of hole and rim
record - verified: concentric, filled ring margin >= 1.5
radio - fixed: the antenna is steeper (26.6 deg, was 21 deg). Its foot (9.5,7) lands exactly on the body's top centerline, and the shallow angle had made a near-parallel blob on the top edge. Its top stays at y 3. audit: mass shifts slightly, flags unchanged.
podcast - verified: arcs concentric with the capsule centre; stand T-join exact
live - verified: waves concentric with the dot, 3+ clear
film - verified: sprocket bars T-join the frame on its centerlines
clapperboard - fixed: the stripes are evenly spaced (tops 8.5/13/17.5, each 2 left at the bottom). In outline they end exactly on the arm's top/bottom centerlines. In filled they run through both edges (2.0 past the top, 1.2 past the bottom, perpendicular), so there are no nubs or slivers at width 2. The arm's near-over 0.02 at the hinge was removed (arm is .F). Hints left: the outline hinge V (arm at 10 deg to the board, which is the hinge design) and the 66 deg filled stripe corners.
tv - verified: antenna legs meet at one vertex (one polyline) and the feet land on the body's top centerline
camera - verified: hump is part of the one body path, lens concentric and 3+ clear
camera-off - fixed: cam_body() takes a bottom-right radius. Filled uses a square corner there (br 0), so the slash gap cuts straight walls and leaves clean 45 deg tips in place of the slivers of a rounded corner. The outline slash now ends at (20.35,20.35), exactly on the body's bottom-right corner centerline, where it had overshot to 21. audit: the box now ends at the body (ctr y -0.20, was 0.00), which is in line with camera (+0.05). Hints left: 45 deg filled tips (slash convention) and the outline lens crescent at width 2 (0.69 white between lens and slash). The crescent is inherent to the standard slash plus the lens size, which round 3 fixed.
camera-flip - fixed: the arrows were redrawn with a chord-aligned head (new _chord_arrow helper). Each head's axis follows the arc's chord over the head's length, so the heads sit on the arc symmetrically and no longer bend off it (near-over 1.15/1.80 before). The arcs keep 3.0 clearance from the body and the outer legs 3.08. Hints left: near-over 1.53/1.57 is the chevron leg-to-arc distance, which is normal for a small head on a curved shaft. The filled heads have crotch wedges like the c_arrows heads.
image - fixed: the mountain ridge ends exactly on the frame's right centerline (x 20.9, was 0.04 over). Sun at (15.5,8.25), r2, 3+ clear of the ridge.
images - fixed: the front picture is drawn natively at its size, not scaled, so the stroke maths is exact. Before, the ridge ended 0.03 over the edge, there was a kink of 2.81 deg, and the gap was thin at width 2. The back path is unchanged.
image-plus - fixed: the sun moved to (13.25,8) so it stays 3+ clear of the badge gap and the ridge; same _image ridge as image
aperture - verified: blade ends land on the ring centerline. Hint left: 60 deg blade tips in filled, which are the blade design.
focus - verified: corner brackets are single paths, the dot is concentric
video - verified: the wedge joins the body on its right centerline; one path each
video-off - fixed: the filled body has a square bottom-right corner, and a filled wedge reaches down to a 45 deg edge inside the slash gap. The slash gap now cuts clean straight edges, without the slivers of rounded corners. Hints left: 45 deg filled tips (slash convention). In outline the slash crosses the body 1.59 from the wedge joint and 0.25 into the corner fillet. This is inherent to the standard slash and the centred camera body (commented in code).
cast - fixed: the frame's left end now stops at y 7.25 and the bottom end at x 14.75, a clean gap of 3+ to the outer arc. Arcs are r5.5/r9.25, concentric about (2,20), and bigdot is at (3,19). The filled clear-gap circle circ(2,20,9.25).G removes the thin gap at width 1.5.
airplay - verified: the triangle badge gap is concentric with the frame opening; ends 3+ clear
subtitles - verified: dashes 3+ apart, filled slots keep margin
screen-share - verified: the arrow shaft ends on the head vertex. Hint left: chevron crotch wedge in filled (c_arrows convention).
audio-lines - verified: bars evenly spaced, centred
waveform - verified: one smooth path, no kinks
list-music - fixed: the flag is now an rpoly joined tangentially to the stem (near-over 2.5 before). Lines end 3+ clear of the note head. The note head is at (15.75,17.25), r2.5, tangent to the stem x 18.25. The T shift was dropped. audit: box 1.8..22.2, mass drift unchanged.

## f_files
file - verified, _shared: doc() fold hint (near-short 0.35 at (19,8); hairline bridges in filled). See report.
file-text - verified: lines 3+ clear of the fold; _shared doc() fold hint as file
file-plus - verified: plus is centred, 90 deg crossing; _shared doc() fold hint
file-minus - verified: _shared doc() fold hint
file-check - verified: check is one polyline; _shared doc() fold hint
file-x - verified: 90 deg crossing; _shared doc() fold hint
file-search - fixed: the handle now starts exactly on the lens ring at 45 deg ((11.25+2.75/sqrt2, 13.75+2.75/sqrt2), was 0.08 short) and runs to (15.5,18). _shared doc() fold hint.
file-code - verified: brackets symmetric; _shared doc() fold hint
file-image - fixed: the ridge fillet r is now 0.625*sqrt2, so its tangent length fits the 45 deg segments. This removes the 0.27 stub. _shared doc() fold hint.
file-audio - fixed: the note flag is one rpoly (12.5,16.25)-(12.5,10.75)-(15.5,12.25) with r0.75, tangent to the stem; .k in filled. _shared doc() fold hint.
file-video - verified: play triangle centred; _shared doc() fold hint
file-archive - fixed: the zip teeth (9.25..10.5 / 8..9.25 at y 5.5/8.5/11.5) are evenly stepped and 3 apart. The upper tooth is clear of the top edge. _shared doc() fold hint.
file-spreadsheet - verified: grid lines T-join the cell frame on its centerlines; _shared doc() fold hint
file-lock - verified: shackle ends land on the lock body's top centerline; _shared doc() fold hint
file-down - verified: _shared doc() fold hint. Hint left: chevron crotch in filled (arrow convention).
files - fixed: the front file's fold runs exactly onto the body vertices in outline (M15 5 ... H20.5). In filled it runs through both edges (M15 3.5 ... H22), so there are no hairline bridges. This demonstrates the proposed doc() fix. Hint left: 45 deg dog-ear tip in filled.
folder - verified, _shared: FOLDER tab kink 1.36 deg at (10.4,4.8)/(11.6,6.4). See report.
folder-plus - verified: plus centred in the body; _shared FOLDER kink
folder-minus - verified: _shared FOLDER kink
folder-check - verified: _shared FOLDER kink
folder-open - fixed: the tab uses tangent Q controls (Q9.72 4 / Q12.28 7.25), which removes the 1.36 deg kinks. The outline back is one path from the bottom-left to the flap. The filled back has an r1 top-right corner and a straight edge under the flap, so the flap's gap no longer cuts the r2.5 corner into a tapered tip. The flap is rpoly r [1.5,1.5,2,0]. Hint left: the 68 deg corner at width 2 where the flap gap meets the r1 corner (1.25 solid strip).
folders - verified: uses _shared FOLDER scaled 0.75, so it carries the same kink (1.38 deg). Front F-gap is clean.
archive - fixed: the handle is now 4 long (10..14 at y 14), centred, with filled slot margin >= 1. audit: the mass-drift flag cleared.
save - fixed: the shutter and label knock-outs run through the top/bottom edges in filled (.k.fo extended paths). This removes the hairline bridges at the edges. The outline is unchanged.
notebook - verified: rings end on the cover's left centerline; lines 3+ clear
book - verified: page edge is one path, tangent to the spine
book-open - fixed: the page curves are tangent where they meet the r1.5 corners (kinks 1.74 deg x4 before), and each page is one closed path. Filled uses a spine knock-out (12, 5..19.6).
library - fixed: the leaning book is 13.5 tall and leans 14.25 deg. That angle is solved so its r1.5 top-left corner is exactly tangent to the middle book's right edge (x 14) at y 9. The filled .F gap then gives clean corners on the middle book. Hint left: outline thin-gap V below the contact point, which is inherent to a leaning book touching an upright. audit: mass drift -1.26 (the lean is the design; box unchanged at 2.2..21.3).
newspaper - fixed: the filled roll seam (6.5, 9.5..18.5) is a knock-out that runs from the fold into the body, so there is no sliver at the seam ends
sticky-note - fixed: the fold ends exactly on the body's edge vertices in outline (M15 20.91 ... h3.91). In filled it runs through the edges (M15 23.5 ... h6.5). Hint left: 45 deg dog-ear tip in filled.
clipboard-list - fixed: the rows are 3.65 apart (y 11.35/15/18.65). With 3.5 spacing the dots left only 0.7 white at width 2 (thin-gap before). The first row is 0.85 solid below the clip's gap and the last dot is 0.85 clear of the bottom edge. audit: new soft flag "offgrid 2/16" for the two row lines off the 0.25 grid. This is deliberate, because 3.75 spacing would cut the bottom margin to 0.75.
signature - verified: one smooth path; baseline 3+ clear
bold - verified: bowls tangent to the stem/crossbar; one path
italic - verified: serifs end exactly on the stem ends
underline - verified: U is one path; underline 3+ clear
strikethrough - fixed: both S halves now end exactly at the bar's centerline (10.75,12)/(13.25,12), tangent to their curves, so they no longer stop short above and below the bar. The same sy scaling is kept.
type - verified: serifs are one polyline with the bar
heading - verified: crossbar ends exactly on both stems' centerlines
align-left - verified
align-center - verified
align-right - verified
align-justify - verified
indent - verified: chevron 3+ clear of the lines
outdent - verified: mirror of indent
pilcrow - fixed: the second stem and the top bar are one polyline (13.5,19.5)-(13.5,4.5)-(17.5,4.5)-(17.5,19.5), so the corner is one path and not overlapping caps. The bowl ends on the stem's centerline.
superscript - verified: the 2 is one path; x crossing 90 deg
subscript - verified: as superscript
text-cursor - fixed: the crossbar is 9..15, so it is clearly a crossbar through the stem and not 2.25 stubs near the serif ends (near-over 2.25 x2 before)
highlighter - fixed: in outline, the tip is one open rpoly that ends on the body's centerline. In filled, the body is solid, a clean .G gap runs across the joint, and the tip is .F.fo, so no slivers appear.
eraser - fixed: the base is moved to y 21 (9..19) so it is 3+ clear of the eraser corner. Before, there was a thin gap at width 2. audit: ctr y +0.05 (was -0.10).
pen-tool - fixed: the slit is now 16.25..21.157 in outline, ending exactly on the nib's bottom tip centerline, where it had poked past and made a nub. In filled it runs through the tip (to 23.5). audit: ctr y -0.15, which is the removed nub. Hint left: 48 deg slit tips in filled (the nib point).
brush - fixed: the ferrule and bristle are one outline path, with the ferrule line at y 12.5. The handle (12, 0.25..8) ends on the ferrule's top centerline, where it was 0.55 short. Filled uses a solid bristle with the ferrule as .F.
paint-bucket - fixed: the handle arc radius is 4.25, so both ends land exactly on the rim's centerline (near-short 0.02 before). audit: ctr y +0.15.
palette - fixed: solid_dot() knock-outs use r+0.5 as a hole in filled, so each dot keeps >= 1 solid margin to the palette edge and the thumb hole
pipette - verified: bulb, collar and tip are separate pieces 3+ apart or exactly joined
ruler - fixed: the ticks end exactly on the ruler's top centerline in outline (8.25). In filled they run through the edge (from 6.25), so there are no bridges. Hint left: near-over 2.0 on the short ticks, which are 2 long by design.
scissors - fixed: the blades now start exactly on the handle rings' centerlines at (8.686,8.329)/(8.686,15.671), 0.23 over before
crop - verified: corners are single polylines, ends 3+ clear
scan - verified: brackets are single paths, the bar is 3+ clear of each
wand - fixed: the wand stroke is now (3,21)-(12.75,11.25), so its end keeps a clear 3+ gap to the big sparkle at every width and does not crowd it at width 2
layers - verified: chevrons parallel to the top plate, 3+ apart
frame - verified: tick marks 3+ clear of the square
shapes - verified: triangle, circle and square are 3+ apart

## tech

# Round 4 joins log: g_tech (60) + h_commerce (47)

Process: joins.py baseline saved in /tmp/rv4_tech/joins_g0.txt and joins_h0.txt; every icon was read at 8x on zoom.py
sheets, fixed, re-rendered with --names and re-checked. Final joins in /tmp/rv4_tech/joins_g1.txt and joins_h1.txt;
final sheets /tmp/rv4_tech/fg-*.png and fh-*.png were all read again. review.py prints no "!!" for either module.
"Gap" means centreline to centreline. Hints left on purpose are explained on the icon's line.

## g_tech
monitor - verified: stand lands on the screen's bottom edge and the base centreline, no other joins
laptop - verified: screen and base are separate (3 clear), no joins
smartphone - verified: home bar 3.5 off the bottom edge, filled slot has a solid margin
tablet - verified: home dot 3.5 off the bottom edge
smartwatch - verified: straps land on the body edge with the gap cut; hands meet at one point (L)
keyboard - verified: key dots 4 apart, bar and dots 3.75 off the edges
mouse - verified: wheel slot 4 off the top and stops inside with margin
printer - verified: tray and body end on the paper's gap; paper .F gap is even
server - verified: slot and dot in each unit, filled margins >=1.5
database - fixed: filled band cuts now follow the same ellipses but stop 1.5 inside the sides (the old H1/H23 tangent run-outs left needle wedges at both side edges); outline unchanged
hard-drive - fixed: divider ends exactly on the rounded side corners (it was 0.03 past them)
cpu - verified: pins land on the body edges, inner die concentric
usb - fixed: arrowhead base 5.5 (stem starts on it), head narrowed to 4 wide; ring moved to x6 and square to x16.5-19.5 so both keep >3 from the head (they were 2.4/2.6), arms re-landed on them
battery - verified: terminal 3 off the body, filled hole concentric
battery-low - verified: charge bar 3.5 inside, consistent with battery-full
battery-full - verified: charge bar concentric with the body
battery-charging - fixed: bolt redrawn point-symmetric about (10.5,12) within the 9.5..14.5 bar height (its tips came within 1.5 of the hole edge in filled)
plug - verified: prongs land on the head top, cord on the head bottom
wifi - verified: arcs concentric, dot clear of the inner arc
wifi-off - fixed: inner arc left out (it grazed the slash at 0.45 and cannot be cleared with the family slash); filled uses round-capped arc pieces stopping 3.5 from the slash instead of the slanted .G cut, which left wedge tips; outline keeps the family overlay
bluetooth - verified: one polyline, crossing at a clean angle
signal - verified: bars 5 apart, common baseline
antenna - fixed: legs meet at (12,11), exactly on the ring's bottom; crossbar at 17.75 lands exactly on both legs (it was 0.02 short)
router - fixed: lights at 6.5 / 10.5 and slot 14.5-17.5 (4 apart, 4 from each side); they were 3.5 apart, 0.7 white at width 2
gamepad - fixed: four kinks (4.1 and 1.7 deg) removed by putting the control points on the straight segments' lines; d-pad near-over hints are the plus sign itself (intended)
cloud - verified: union shape from _shared; its 1.82 deg kink at (7.4,19) and 0.01 stub at (18.75,10.25) are in _shared cloud_el (reported, not edited)
cloud-upload - verified: shared cloud hints as above; arrowhead near-overs are the head's own lines; filled thin-ink is the standard 45 deg arrow crotch also used by f_files and e_media
cloud-download - verified: same as cloud-upload
cloud-off - verified: family slash (overlay outline, .G filled); filled 45 deg corner at (16,19.5) is the family slash corner; shared cloud hints as above
terminal - verified: prompt chevron and cursor clear of the edges
code - verified: two polylines, no joins
braces - verified: arcs tangent throughout, mirror exact
git-branch - verified: branch curve leaves the node tangentially and lands on the left stem
git-commit - verified: lines land on the node ring
git-merge - fixed: merge curve start moved onto the top node ring along the same r11 arc (it started 0.05 outside it)
git-pull-request - verified: arrowhead near-overs are the head's own lines; curve tangent
bug - fixed: antennae and lower legs start exactly on the dome / body curves (0.03 and 0.15 off); centre seam ends 3 above the bottom (was 2.5)
qr-code - verified: finder squares concentric, filled .F gaps even
barcode - verified: bars 3 or more apart
webhook - verified: arms meet at the hub and land on the node rings, rotationally exact
binary - verified: digits separate, 1's flag is one polyline
bar-chart - verified: axes one path, bars 2 clear of the axes
bar-chart-horizontal - verified: same as bar-chart
line-chart - verified: one polyline with rounded corners
area-chart - verified: one closed path with Z
scatter-chart - verified: dots >=3 apart and clear of the axes
pie-chart - verified: wedge and slice separated by an even gap
activity - verified: one polyline
gauge - fixed: needle end at (14.25,12.75), 3.07 short of the dial arc (was 2.6)
table - verified: grid lines land on the frame; filled cuts run through the edges
candlestick - verified: wicks land on the bodies
presentation - verified: legs land on the board bottom, trend line clear of the edges
kanban - verified: bars stop >=3 from the edges
funnel - verified: outline bands end on the sides; filled cuts run through
monitor-smartphone - fixed: phone dot is now a stroked point (radius w/2) instead of a 0.7w dot, so it keeps 1 unit of white to the 6-wide phone at width 2 (was 0.6); the "stub 0.01" hint is that point and is intended
sd-card - verified: contacts 3 apart and clear of the edges
mouse-pointer - verified: one closed rounded path
cursor-click - verified: rays clear of the cursor and each other
satellite - fixed: panel divider runs along the arm axis (cells 3.25 deep, the cross divider left 2.25-wide cells), so the arm reads straight through the panels; filled shows it as a slot stopping 1.25 inside each panel
bot - fixed: antenna stem ends on the knob's centreline (4.5) instead of inside its fill (5)

## h_commerce
shopping-cart - fixed: basket corner at the handle is sharp, so the handle runs straight into the basket's left edge (the r0.75 fillet left the handle ending off the outline)
shopping-bag - verified: handle lands on the bag top, filled smile cut has margin
shopping-basket - verified: handles land on the rim, slats stop with margin
store - fixed: awning sides are now common tangents of the r1.5 top corners and the end scallops (removed a 22 deg kink at each side); wall starts at 13.5, 3 below the scallops (was 2.5)
credit-card - verified: stripe ends on the sides in outline and stops with margin in filled
wallet - fixed: flap rises at ~30 deg from x10.5 to a true r1.75 fillet (the old 15 deg crotch left a long needle of white and had a 3.3 deg kink); clasp r3 -> r3.5 so the dot has 1 unit of white; filled edge restore widened to match
banknote - fixed: side dots at 5.75 / 18.25 so they keep 1 unit of white to the centre ring (was 0.85)
coins - fixed: back coin's arc stops 3 from the front coin (was 2.25)
receipt - verified: zig-zag corners exact, lines stop with margin
dollar-sign - verified: stem near-overs are the stem passing the S ends (intended)
euro - verified: bar near-overs are the bars passing the C (intended)
pound - fixed: lower curve r5.625 is tangent to the stem (the r4 curve kinked)
yen - verified: arms meet on the stem top, bars land on the stem
bitcoin - verified: near-overs are the serifs past the B (intended)
percent - verified: slash clear of both rings
piggy-bank - fixed: tail now starts exactly on the body ellipse, square to it, and flicks out to end 3.2 clear (old curl came back to 2.15 and started 0.09 off); eye moved off the snout seam; slot centred on the body
calculator - fixed: keys 4 apart at x 8/12/16, aligned with the display (were 3.5 apart, 0.7 white at width 2)
ticket - fixed: 15 tall with perforation dots 4 apart at 8/12/16 (were 3.5 apart)
badge-percent - verified: rounded star one closed path; slash and dots clear
badge-check - verified: check centred and clear of the star
truck - fixed: outline is one silhouette whose bottom line lands on the wheels' horizontal diameters, chassis joins wheel to wheel (the free ends sat 1.5 off the wheels), wheels at 7/17, divider ends 3 clear of the rear wheel; filled uses fixed wheel cut-outs and sharp bottom body corners so no needle slivers remain
box - verified: Y lands on the rounded corners, filled Y cuts stop with margin
package - fixed: strap starts exactly on the hex edge (0.02 off)
package-check - fixed: outline trim ends both >=3 from the check; filled uses a fixed r5.75 cut-out that crosses the hex edges cleanly; the filled vertical crease is left out because it would graze that cut-out (0.25 off) whatever its radius
landmark - verified: columns 3 clear of roof and base
briefcase - verified: handle lands on the body, filled band stops with margin
hand-coins - fixed: reworked joins (same hand + coin): hand top and thumb loop are one path, thumb loop 3 deep with its underside 3 above the palm (was 1), fingers are parallel edges 3.5 apart with a tangent tip (removed 5.4 and 1.3 deg kinks), upper edge lands exactly on the thumb loop at a 45 deg crotch (was 0.44 off), lower edge 3 clear of it; coin 3.3 clear of the hand
gem - fixed: outline girdle ends exactly on the rounded side corners (was 0.35 past); filled girdle stops inside, upper facet cuts run out through the top edge, and the lower facet is cut whole (the small triangle it left had needle tips)
safe - verified: feet land on the body bottom (near-overs are the feet, intended); dial concentric
scale - fixed: pan hangers meet at (x,7), exactly on the beam (were 0.25 below it)
lock - verified: shackle lands on the body top
unlock - verified: shackle end clear of the body
lock-keyhole - verified: keyhole stem starts at the solid dot's centre on purpose (near-overs are that overlap)
key - verified: shaft lands on the ring, teeth on the shaft
key-round - fixed: shaft starts exactly on the ring at (10.757,13.243)
password - verified: dots 5 apart, clear of the edges
shield - verified: one closed path with Z
shield-check - verified: check clear of the outline
shield-alert - verified: bar and dot clear of the outline
shield-off - verified: family slash; filled 45 deg corner at the upper left is the family slash corner (same as cloud-off and the other *-off icons)
shield-user - fixed: mini person drawn to fit: head 3 above the shoulders (was 1.4), shoulder ends >=3 from the shield (were 2.5), filled bust cut as area plus outline so its base is one flat edge
fingerprint - verified: arcs concentric, ends clear
scan-face - verified: corners one path each, face clear of them
id-card - fixed: head r1.5 at (8.5,9.5) 3 below the card top and 3 above the shoulders (was 2.25), shoulders end 3 above the bottom; filled head is a solid white disc; text lines at 9.5 / 14.5
siren - fixed: highlight arc concentric with the dome (centre 12,13; it was 0.5 off), which also gives 1 unit of solid margin in filled (was 0.5)
ban - verified: outline slash ends on the ring, filled cut stops with margin
tags - fixed: hole moved to (7,8.5) so its ring keeps 3 from the tag's top and left edges (was 2.5)

## places

# Round 4 log: places (icons/i_places.py, icons/j_life.py)

Joins pass. Tools: joins.py (before: /tmp/rv4_places/joins_before.txt, after: joins_after_i.txt /
joins_after_j.txt), zoom.py sheets read for every icon after every change and again for both whole
modules at the end, a local pairwise centerline-distance script for the gaps. review.py prints no "!!"
for either module. "gap" = centerline to centerline distance; >= 3 means >= 1 unit white at width 2.
Hints still printed by joins.py are explained on the icon's line.

## i_places (54)
sun - verified: rays end 3 off the core at every angle, all separate, exactly symmetric
moon - verified: one closed crescent path, both horns are clean sharp corners
moon-star - verified: star 3+ clear of the crescent, star points clean
cloud-sun - verified: rays radial and 3 clear of the cloud; the 1.33 deg kink and 0.01 stub joins.py reports are inside the shared cloud_el union (see report), invisible at 8x
cloud-moon - verified: crescent 3 clear of the cloud gap; same shared cloud_el kink/stub note
cloud-rain - verified: drops 3+ apart and 3 below the cloud; shared cloud_el 2.3 deg kink / 0.01 stub note
cloud-drizzle - fixed: upper dashes now 17.25-18.75 (all dashes 1.5 long, nearest ends 3.08 apart, were 2.96); shared cloud_el note
cloud-snow - verified: flakes (dots) 3+ apart and clear of the cloud; shared cloud_el note
cloud-hail - fixed: hailstones moved to (7.75,18.25) (16.25,18.25) (12,21): 3.06 apart (were 0.4 white at width 2); shared cloud_el note
cloud-lightning - verified: bolt corners clean, bolt top 3 below the cloud; shared cloud_el note
cloud-fog - verified: fog lines 3 below the cloud and 3 apart; shared cloud_el note
wind - verified: each gust is one path, the curls are tangent to the straight runs
snowflake - fixed: chevrons vertex at r 5.75 with 4.25 arms at 45 deg so each arm end is 3.0 off the neighbouring spoke (was 1.94)
thermometer - verified: bulb + tube one closed path, mercury line centred, scale ticks 3 apart and 3 off the tube
droplet - verified: one path, tip a clean corner, highlight arc 3 clear of the outline
umbrella - verified: the top knob is a deliberate 0.75 stub (joins near-over 0.75), canopy scallops tangent, handle on the canopy centreline
rainbow - fixed: filled middle band knock-out now runs right through the flat bottom (stopped on it and left a sliver)
sunrise - verified: arrow head symmetric on the shaft, sun half-disc ends on the horizon line, rays radial with 3 gaps
sunset - verified: as sunrise
leaf - fixed: stem now ends exactly on the leaf tip (poked about 1.1 past it into the leaf)
tree - verified: one closed outline, tier corners clean, trunk starts on the base edge
flower - fixed: petals drawn as exact arcs meeting at the notches (the union had 1.3 deg kinks), centre ring 3.0 from the petals (closed up at 2), stem starts exactly at the bottom notch (was 0.04 short), leaf 3.5 clear of the petals (thin gap before)
sprout - verified: leaves branch tangentially off the stem (deliberate fan); joins clean
mountain - fixed: filled W snow-line knock-out runs 2 past both slopes so the cap is cleanly separate; the thin-ink hints left are the 53-58 deg corners where the cut crosses the slopes (clean sharp corners, not slivers)
waves - verified: three identical tangent-continuous waves, 5.5 apart
flame - fixed: notch moved to (9.75,9.25) so the inner drop's tip is 3.2 from it (was 1.06: touched at every width)
map - fixed: fold lines end exactly on the fillet midpoints of the reflex/convex corners (were 0.08 off: notch/bump)
map-pin - verified: pin one path, tip clean, ring concentric with the head
map-pin-plus - verified: plus centred on the head arc centre, arms 3+ from the outline
globe - fixed: meridian lens now meets the ring exactly at top and bottom (2 / 22, was 2.25 / 21.75)
route - verified: the S path is tangent throughout and its ends meet both end circles exactly
signpost - verified: post top above the sign is deliberate (2, joins near-over 2.0); boards T-join the post exactly
building - verified: windows are dots 3+ apart, door arch meets the base exactly
building-2 - fixed: body is one closed outline (the separate ground line overhung only 1 and made two bumps at the bottom corners); party wall T-joins exactly
car - fixed: roof is one filleted polyline with true tangent corners (had 2.3 deg kinks at the roof corners)
bus - fixed: mirrors now 3 off the walls (were 2.25: closed up at 1.5 / 2), wheels start exactly on the body's corner arcs (were 0.05 short), body 14 wide to make room, lights / window 3+ apart
train - fixed: rails now start exactly on the body's corner arcs (were 0.03 short)
plane - verified: one closed outline, all corners clean
bike - fixed: bottom bracket raised to (12,12.5), wheels at y 16.25, so every tube clears both rims by >= 3.08 (on the axle line it sat 2 from each rim and the down tube passed 1.06 from the front rim, merging at 2); chain stay / down tube meet at a clear 34 deg corner; frame one closed polygon; seat post and stem continue the seat tube / fork. Saddle near-overs (1.5 / 1.32) are the saddle's own half-lengths on the post (deliberate)
ship - verified: hull one path, cabin T-joins the deck exactly, mast on the cabin centre, waves 3 below the hull
anchor - fixed: open chevron barbs replaced by solid flukes (same outline); the inner leg end sat 1.5 off the arc and closed up at 2
fuel - fixed: ground line overhang 2 each side (was 1.5), same as hospital; hose starts exactly on the pump wall; window knock-out keeps 1.75 solid margin. near-over 2.0 = deliberate overhang
parking - verified: P bowl tangent to its stem, 3+ inside the frame
luggage - verified: wheels are deliberate 1.75 stubs under the case (joins near-over 1.75); handle meets the lid exactly; straps 3 apart
tent - fixed: tent 1 narrower each side so the ground overhangs the filleted corners by 2 (was 1: small bumps), door rebuilt parallel to the new sides; filled draws the ground last so the door hole no longer cuts it to a half-width sliver
clock - verified: hands pivot on the exact centre, 3+ from the ring
alarm-clock - fixed: legs start exactly on the ring and are radial (were 0.16 short: notch at 1.25); near-over 2.47 = the leg's own length
timer - verified: crown and button meet the ring exactly; button is a deliberate radial stub (near-over 2.46 = its length)
hourglass - fixed: waist 3 wide (was 2.5, closed up at 2) and sand line 3 above the base (was 2.75); bar overhang 2 is deliberate (near-over 2.0)
calendar - verified: rings deliberately cross the top edge by 2 each way (near-over 2.0); filled .F ring notch clean; header line exact on both walls
calendar-days - verified: as calendar; day dots 3+ apart and from the walls
calendar-check - verified: as calendar; check is one polyline, centred
calendar-plus - verified: as calendar; plus centred
calendar-x - verified: as calendar; x centred, clean crossing

## j_life (31)
bed - verified: headboard / mattress / frame meet exactly, pillow 3+ clear
bath - fixed: legs start exactly on the tub's corner arcs (were 0.39 below: bump); rim overhang now 2 each side as the ground lines (near-over 2.0 deliberate); tap starts on the rim
sofa - verified: back and seat one path each, .F gap clean in filled
lamp - verified: shade corners filleted, pole T-joins shade and base exactly
door - verified: door frame ends on the ground line, overhang 2.5 deliberate, knob 3+ from the edge
coffee - fixed: handle's lower arm now ends exactly on the cup's arc (was 0.48 short); steam 3.0 above the cup (near-over 2.4 is a projection, the real gap is 3.0)
utensils - verified: fork prongs meet the bowl, knife blade one path, handles exact
pizza - fixed: tip is a true r 1 fillet (4.2 deg kinks), crust line ends exactly on the sides (outline) and runs right through them (filled; slivers before); pips r 0.5 placed with >= 1 white/solid at 2 (r 0.8 pips nearly touched the crust and sides); outline pips are drawn as unstroked discs (stroked circles with r < w/2 rasterised with a pin-hole)
apple - fixed: stem leans left and the separate leaf (0.8 size, 15 deg flatter) sits 3.1 from the body and 4+ from the stem (was 1.1 / 1.9: closed up at 2)
wine - fixed: bowl sides are true tangents of the bowl circle (3.4 deg kink); liquid line exact on the bowl
cake - verified: candles T-join the top, flames separate dots 3 above, wave exact on both walls
ice-cream - fixed: filled gets a full-width gap under the scoop so the cone gap no longer leaves two horns at the scoop's bottom corners
cookie - fixed: last chip moved to (15.5,16.75), 1.1 white from the rim at 2 (was 0.75); bite corners are clean sharp corners
heart-pulse - fixed: pulse ends and peak 3.0 clear of the heart (were 2.57 / 2.62); the filled thin-ink at the zigzag's lower V is its sharp 56 deg corner (clean)
stethoscope - verified: tubes tangent, chest piece meets the tube exactly
pill - fixed: band is an exact T-join in outline; in filled the knock-out runs right through both edges (stopped on them and left slivers)
syringe - fixed: barrel's left end is square and sits on the flange (rounded corners made notches); scale marks run through the barrel edge in filled; flange overhang 1.5 deliberate (near-over 1.5)
hospital - verified: ground overhang 2 deliberate (near-over 2.0); cross centred; door arch ends on the ground
bandage - fixed: as pill, both band knock-outs run right through the edges in filled; outline bands exact
brain - fixed: folds moved 0.5 out so they keep 3 from the midline (were 2.5)
dna - fixed: the end rungs (3.25 / 20.75) left the strand tips as 1.25 stubs past them; dropped, so outline and filled both show the two rungs in the middle loop
accessibility - fixed: arms are a clear 40 deg V (were 24 deg: an almost-straight kink); the filled thin-ink at the crotch is the legs' sharp 66 deg corner (clean)
glasses - fixed: bridge ends exactly on both lenses; temples are true tangents of the lens circles (ended 0.04 off at a 7 deg angle)
shirt - verified: one closed path, neck arc meets the shoulders exactly
paw-print - fixed: toes 0.95 size and nudged so pad / toe / toe gaps are 3.08-3.19 (were 2.55 / 2.72 / 2.96)
dumbbell - fixed: small plates have square inner ends sitting on the big plates (their round corners notched them); bar T-joins exactly
ball - fixed: seams end exactly on the ring (were 0.02 off) and in filled run on along their own tangent right through the ring (slivers before)
dice - verified: pips 3+ from the walls and each other
graduation-cap - fixed: side corners r 0.75 so the tassel starts on the straight edge, exactly on it (was 0.6 short of the r 1.5 corner arc)
carrot - fixed: side leaves spread so the centre leaf tip is 3.2 from them (was 2.46); remaining near-over 2.38 pairs the outline ridge with its own filled-only copy (never drawn together)
fish - fixed: tail tip sharp so it meets the body's corner exactly (r 0.5 left it 0.19 off); eye 1.1 white from the body at 2 (was 0.6)

## dev

# Round 4 joins pass: k_dev (51 icons)

Tools: joins.py before/after (/tmp/rv4_dev/joins0.txt, joins2.txt; 26 -> 36 icons with no hints), zoom.py
sheets read before and after every fix and again for the whole module at the end (/tmp/rv4_dev/z-*.png),
variant sheets at 240-400px for each fix (/tmp/rv4_dev/v*.py), exact ray/circle and cubic-split maths for
the new end points. Other modules were mid-edit, so the checks ran with only k_dev loaded
(/tmp/rv4_dev/tools/zk.py); review.py k_dev at the end: no "!!" lines.
Result: 35 verified, 16 fixed.

terminal-square - verified: prompt chevron and underscore clear of the frame, knock-outs clean in filled
code-xml - verified: chevron corners one path each, slash clear of both chevrons
brackets - verified: each bracket one path with rounded corners
parentheses - verified: single tangent arcs, no kinks
variable - verified: cross centred, ends well clear of the parentheses
function - verified: f curve tangent throughout, crossbar crosses the stem cleanly; knock-out runs clean in filled
regex - verified: asterisk spokes meet exactly at the centre, dot clear
square-slash - verified: slash clear of the frame by more than 3, filled knock-out stops with a solid margin
search-code - fixed: handle now starts exactly on the lens ring (was 0.28 short at (16,16), notch at 1.25)
replace - fixed: arc arrows shortened to -79..-11 / 101..169 so tips sit 3.1 clear of the tiles (were 1.5 off and touched at w2); near-over hints left on purpose = the arrowhead legs' free ends
diff - verified: plus arms meet exactly at the centre, minus separate
equal-not - verified: slash crosses both bars cleanly at the same angle
option - verified: corners one path, separate bar 3 clear
infinity - verified: one closed tangent curve, clean crossing at the centre
git-fork - verified: branches tangent into the stem, stem ends exactly on the rings
git-compare - verified: lines end exactly on the rings, curves tangent; near-over hints left on purpose = arrowhead legs' free ends
git-pull-request-closed - verified: line ends exactly on the rings, cross separate and clear
git-graph - verified: branch curves leave/enter the rings exactly, tangent S-curves
git-branch-plus - verified: branch starts exactly on the ring, plus clear of the branch end
server-cog - fixed: filled lower rack is now one closed C shape ending straight at x11 (the gap circle left wedges); outline unchanged
server-off - fixed: slash now runs exactly corner to corner of the rack radii (was 0.33 over), top led mark dropped (2.8 from the slash), filled gap stops inside the racks; thin-ink hint left on purpose = the standard 45-degree slash-gap tips at the rack edges
database-backup - fixed: body cut with one closed shape round the badge (no gap circle), band knock-outs run through the cut; clock r4 with 1.0 hands (r3.5 closed to a hairline at w2); thin-ink at the walls left on purpose = band knock-outs leave the walls tangentially exactly as g_tech `database` does (sync if tech changes it)
database-search - fixed: same body cut as database-backup; handle now starts exactly on the lens ring (was 0.33 short); thin-ink as database-backup, same reason
database-zap - fixed: same body cut as database-backup (shared db_trim); thin-ink as database-backup, same reason
cloud-cog - fixed: outline trim now ends exactly on the r7 clearance circle round the cog; filled is cloud minus that circle as one closed shape (gap circle left a wedge)
container - verified: ribs clear of the frame, knock-outs stop with solid margins
boxes - verified: cube edges meet exactly at the vertices, knock-out Ys clean
network - fixed: side spokes now start exactly on the hub's rounded corners (were 0.10 off)
workflow - verified: connector leaves and enters the tiles exactly, corner one path
memory-stick - fixed: chips are solid with a hole in filled, solid tiles in outline (2.5-wide hollow chips closed to a hairline at w2)
cable - verified: cord tangent, enters plugs exactly, prongs separate
ethernet-port - verified: outline one path, contacts clear, knock-outs stop with solid margins
globe-lock - fixed: rim and left meridian meet exactly at the bottom pole (ends were 1.3 apart and blobbed at w2), both lenses start exactly on the top pole (was 0.25 short, as `globe` was); filled is the disc minus a circle round the lock, knock-outs end exactly 1 inside that cut; lock without gap/solid tricks
bug-off - fixed: lower legs and antennae start exactly on the body / dome (0.15 / 0.03 off), legs and the left antenna that came within 1.5 of the slash dropped, belly line dropped; filled drops the head/body separator (it met the slash gap at 45 degrees and left pointed wedges); remaining thin-ink at (17.5,14) left on purpose = standard 45-degree slash-gap tip at the body wall
bug-play - fixed: leg/antenna roots exact as bug-off; belly line dropped (at 3/4 size it ended 1.9 from the body and clogged at w2)
flask-conical - verified: near-over 1.5 = the lip overhang (intended); filled thin-ink = the 60-degree level notch running fully through the slanted walls (clean through-cut, accepted)
test-tube - verified: near-over 1.9 = the rim lip overhang (intended); level knock-out runs fully through
file-json - verified (own parts): braces clean; near-short 0.35 and filled hairline at the fold come from _shared DOC_FOLD (fix described in the report)
file-terminal - verified (own parts): prompt clean; fold hint from _shared DOC_FOLD as file-json
file-diff - verified (own parts): plus/minus clean; fold hint from _shared DOC_FOLD as file-json
folder-git - verified (own parts): commit lines end exactly on the ring, near-over 2.25 = their free outer ends; kink 1.36 at the tab is _shared FOLDER (fix described in the report)
folder-code - verified (own parts): chevrons clean; tab kink from _shared FOLDER as folder-git
repository - verified: commit lines end exactly on the ring, near-over 2.25 = their free outer ends; spine and page curve one path
book-code - verified: book one path, chevrons clear of the page line
list-tree - verified: stem corner one path, branch T-join exactly on the stem centreline
folder-tree - fixed: folders resized/placed so the stem ends exactly on the top folder and the branch T-joins the stem exactly (branch was 2.25 below the folder)
logs - verified: separate dashes, gaps >= 3
wrench - verified: one closed outline, jaw concave corner is an intended clear corner
hammer - verified: head and handle meet cleanly, filled knock-out runs through
construction - fixed: posts moved to x 4.5 / 19.5 so they join the outer stripe ends exactly (sat 1.5 off); filled stripes are pills ending 1.25 inside the board edges
atom - fixed: orbits are exact rotated ellipses starting at their minor vertices (removed a 1.9-degree kink), nucleus r1 (r1.5 left 0.5 white at w2); the woven triangles between orbits close to sub-pixel specks at w2 for any orbit width (inherent to three crossing orbits), kept

## design

# Round 4 log: l_design (54 icons), joins pass

Every icon was checked at all six tiles (outline and filled at 1.25 / 1.5 / 2) on the zoom.py sheets, with close-ups at 500px
for pencil-ruler, swatch-book, bezier-curve and case-sensitive. Arrowhead hints (`near-over 2.12`) are the leg ends of the
shared small head (3 long, 45 deg): they sit 2.12 off their own shaft by design. Every other leg end, tip and stroke end was
also checked against the strokes near it: at least 3 apart, centre to centre.
Result: 13 fixed, 41 verified. joins.py: 41 of 54 icons have no hints; the hints left are explained below. review.py: no "!!".

app-window - fixed: the header dots were dot() (r 1.4 at width 2) in a 6-tall header, leaving 0.6 white to the frame and divider (and a 0.5 ink sliver to the divider cut in filled); now fixed r1 dots (knock_dot: a solid disc in outline, a hole in filled), 1.0 clear at width 2
panel-top - verified: divider ends exactly on the frame sides (straight part); filled cut inset 1.75 leaves a 1.75 solid margin
panel-bottom - verified (same as panel-top)
panel-right - verified (same, vertical)
layout-template - verified: separate cells and lines; lines 3.25 apart, 3.5 from the cell
layout-list - verified: lines 3.25 apart, 3.5 from the cells, cells 3.5 apart
align-objects-top - verified: bars 3.5 below the edge line, all clear
align-objects-bottom - verified (flipy)
align-objects-middle - verified: line pieces end exactly on the bar sides (x 5/10/14/19 at mid-height, straight parts)
align-objects-center - verified (rot90)
distribute-horizontal - verified: box 4.5 from each edge line
distribute-vertical - verified (rot90)
component - verified: four separate diamonds, facing edges parallel and 3.54 apart (centreline)
blocks - verified: separate cells, gaps 3.5
bezier-curve - fixed: the curves ended at (10.5, 7.5), 0.13 past the anchor's rounded corner (bump at the corner); now they end exactly on the corner arc's 45 deg point and arrive along that corner's normal (last handle at 45 deg). Handle lines end exactly on the circles and on the anchor's straight sides
lasso - fixed: 1.0 deg kink at the junction (10, 15.5) (incoming -31.0 deg, outgoing -32.0 deg); next handle moved 0.1 so the tangent is continuous. Tail crossing ~90 deg, clean
vector-square - verified: edge lines end exactly on the node squares' straight sides
pencil-ruler - fixed: (1) collar line ended 0.03 past the r1 fillets of the collar corners: those two corners are now sharp (r0), collar ends exactly on them; (2) ruler ticks ran to 2.5 from the far edge (near-touch at 2): now 2 long, 3 from the far edge and 3 from the ruler ends (y 4.5); (3) filled: collar, ferrule and tick knock-outs ended tangent to the outer edge (hairline slivers at all 8 ends): they now run right through as full notches, the filled ticks sitting 0.5 further out so the strip between tick and pencil gap stays >= 1.5 at width 2. Hint left: near-over 2.00 = the tick's own length measured to the edge it starts on
drafting-compass - fixed: legs started 0.015 inside the head circle; now computed exactly on it, along each leg's line to its foot. Top knob is a deliberate stub sitting exactly on the circle (hint near-over 1.50 = its own length); the arc is concentric with the head and crosses the legs cleanly
square-dashed - verified: corner dashes are the arc plus a 0.2 tangent straight at each end (stub hints) - no direction change, so no kink or wobble; equal 3.25 gaps kept (the shared dash gap)
circle-dashed - verified: equal arcs, equal gaps
group - verified: same frame as square-dashed (stub hints, see above); the occluded square's edge meets the circle exactly on its centreline (boolean); filled gap clean
ungroup - verified: equal corner dashes, gaps 3.25
flip-horizontal - verified: triangles 3 from the axis; filled triangles keep a 1-unit gap to the dashes at 2
flip-vertical - verified (rot90)
resize - verified: shaft ends exactly at the head's corner tip; head 3.5 from the frame, frame ends 4.3 from the box
dimensions - fixed: the head leg ends were 1.9 from the box (thin gap at 1.5, near-touch at 2); box now 12 at 9.75 (r2.5), arrows from 9.75 to 21.75 so they still span the box edges exactly; leg ends 3.1 from the box; re-centred (bbox +0.05)
blend - fixed: filled lens cuts stopped 12 deg short of the tips; their round ends were 2.1 apart, a 0.1 hairline bridge at width 2; now 20 deg short: ends 3.3 apart, a solid bridge >= 1.3. Outline lens boolean exact
contrast - verified: half disc 3.5 inside the ring, straight side meets the arc in one closed path
sun-moon - verified: rays 3 from the disc; the solid half shares the disc arc exactly
swatch-book - fixed: the three colour bands ended 0.42 apart from each other and from the crossings of the card edges (a lumpy near-miss at both junctions). Bands now at the exact distance 3.5(1+sqrt2) where the card-edge crossings and band ends coincide, drawn as ONE zigzag polyline (3,9)-(10,9)-(15,14)-(15,21) (snapped to the grid: ends exactly on the card edges, middle leg exactly 45 deg, corners 0.04 from the crossings). Filled: the slots on cards 2 and 3 ran into the card gaps (bulb notches); at this band distance the visible strip is too narrow for a slot with a solid margin, so those two cards are plain solids in filled, card 1 keeps its slot at the outline band height. Hints left: stub 0.05 at (10,19) = card 2's edge crosses card 1's edge 0.05 above the tangent start of card 1's corner arc (invisible; the fan geometry fixes it); filled thin-ink = the 45 deg wedge tips of the fanned cards where they meet card 1's gap - the shape of the fan, not slivers
paint-roller - verified: handle starts exactly on the roller's right side and ends exactly on the grip top (straight parts)
spray-can - fixed: nozzle tip was 3 from the first spray dot, but dots grow to r1.4, leaving 0.6 white at width 2 (thin gap outline and filled); nozzle now ends 3.5 before the dot (dots moved +0.25, whole icon shifted -0.25 to stay centred). Nozzle starts exactly on the cap side; cap sits exactly on the body top. Hint left: near-over 1.50 = the nozzle's own length
case-sensitive - fixed: crossbar ends were rounded (4.33/10.67, 0.003 off the legs); now computed exactly on the legs. 'a': stem tangent to the bowl at its right point and as tall as the bowl, so its ends meet the bowl symmetrically top and bottom (hint near-over 1.45 = stem end to bowl; that shallow crotch is the round-bowl join, intended)
letter-spacing - verified: crossbar exactly on the A legs (9/15 at y9.5); arrow tips 3 from the guides; arrowhead hints only
line-height - verified: arrow tips 3 from the guides; arrowhead hints only
line-weight - verified: three separate bands, equal ink gaps
text-input - verified: text line and caret 3 apart; filled cuts well inside the field
dropdown - verified: line and chevron 3 apart
accordion - verified: chevrons 3 from their lines and from the panel
tabs - verified: the back tab ends exactly on the body's sharp corner (21,9), collinear with the body side, and exactly on the top edge at (14,9); tab gap 3
modal - verified: line 3 / 4 inside the inner dialog, dialog 3.5 from the frame
carousel - verified: brackets 3 from the card; indicator dots and dash >= 1 white at width 2
progress - verified: fill bar 1 inside the pill in outline (fill-only shape), filled hole clean
sitemap - fixed: the trunk was two collinear lines meeting at the bus (two caps on one point); now one trunk line through the bus. All drops end exactly on the box tops (straight parts), bus corners r1.5
breakpoints - verified: arrows 4.9 apart from leg ends to the next shaft; arrowhead hints only
spacing-horizontal - fixed: the 7-long arrow put its two heads' leg ends 2.76 apart (0.76 white at width 2); bars 3.5 -> 3.25 wide (outline slot still 1.25 clear at 2), arrow 7.5 long: leg ends 3.26 apart, tips still 3 from the bars. Arrowhead hints only
spacing-vertical - fixed: follows (exact rot90)
radius - verified: arc tangent to both straights; corner dot 3.9 from the arc
union - verified: one boolean outline, clean concave corners
subtract - verified: solid part's edges meet the front square exactly (boolean), crossings on straight parts
intersect - verified: edges cross at 90 deg on straight parts, solid lens exact
exclude - verified: one XOR outline; crossings on straight parts
diamond - verified

Final checks: joins.py l_design leaves hints only in the icons above, each explained; zoom sheets re-read; review.py l_design
prints no "!!" lines; audit shows no new flags (spray-can and dimensions re-centred).


## Round 4b, Dec 10: the last three spots

- Filled "off" icons (bell-off, mic-off, camera-off, video-off, eye-off, shield-off, cloud-off, server-off, bug-off, phone-off): the slash gap now leaves rounded corners (radius 0.45 x width) instead of sharp 45-degree tips, through a new `.R` flag on the gap, so the whole family matches. Slivers thinner than 0.9 x width beside the gap are dropped too, which cleans up eye-off's left piece. wifi-off already ended its arcs with round caps, so it matched as it was.
- server-off (filled): the gap now runs the full slash, corner to corner, and the bottom slot is shorter so it keeps a solid margin. At 2 the outer rack corners outside the slash stay as small rounded pieces.
- library: the third book no longer touches the middle one. It stands on the baseline tilted 12 degrees, 3.5 x 14 with r1.5 corners, at least 3 clear of the middle book, so there is no narrow wedge in either style.
- atom: the six small triangles where two orbits cross are drawn solid at the 2 weight only (new `min_w`), so they no longer close up into specks. At 1.25 and 1.5 they stay open as before.

Checks: all three re-read at 7.5x, outline and filled, 1.25, 1.5 and 2. joins.py: 516 of 605 icons with no hints (was 509). review.py: no "!!" lines. build: no suspects (icons with `.R` gaps are allowed a larger raster difference, since the reference keeps the sharp tips on purpose).
