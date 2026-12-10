# Geometry pass, Dec 10: one line per icon

Also: star enlarged to match heart's optical size (star-half follows), satellite rebuilt with a larger body and clear panels, shared folder tab snapped to the 0.25 grid.

## core

# Round 3 geometry pass: a_core (22) + b_interface (77)

Tools: audit.py before/after (/tmp/rv3_core/audit_*), review.py on both modules, family.py sheets for
circles, squares, shapes, arrows/arcs, toggles/sliders, eye, bells, stars, bookmarks, clipboards,
thumbs, faces, magnifiers, trophies. "near-sym" flags were cross-checked with an exact mirror test
about the canvas centre at 480px (/tmp/rv3_core/tools/rsym.py): every symmetric icon below is exact
(filled 0.00%; outline <1% is cairosvg's <rect> rasterisation), so those flags are raster-bbox noise.

## a_core
home - verified (mass-drift = solid house body; bbox centred)
search - verified (lens r7.5, handle gap ok; matches zoom-in/out)
heart - verified
star - verified (+0.25 bbox drop is the intended optical centring; note: reads a little small next to heart, see report)
bell - verified (bbox +0.35: clapper below the rim; left as reference, no bell copies elsewhere would drift)
user - verified
users - verified
settings - verified (offgrid = trig tooth points, intended)
menu - verified (rows 6/12/18, equal gaps)
x - verified
check - verified
plus - verified (near-sym-tb is raster noise; exact)
minus - verified
info - verified (near-sym-tb inherent: dot vs stem; content centred)
help-circle - fixed: dot 17.1 -> 17.25 (on grid, 3.0 clear of the hook at width 2)
alert-triangle - fixed: body sat 0.9 low; now (12,2)/(22,20)/(2,20), same 20 width, 0.4 taller, bbox +0.2 (triangle mass is naturally low); mark moved with it (stem 8.75-13, dot 16.25)
check-circle - verified
x-circle - verified
arrow-right - verified (mass-drift = head)
chevron-right - verified (+0.25 bbox is optical: tip vs open ends)
refresh-cw - verified (arc head 4.25 kept as the arc-arrow size; see report)
download - verified

## b_interface
plus-circle - verified
minus-circle - verified
alert-circle - verified (mark centred; tb flag inherent)
alert-octagon - fixed: R so the flats land on 2.5/21.5 (was 2.48/21.52, off-grid)
check-square - verified
x-square - verified
plus-square - verified
minus-square - verified
square - verified (exactly symmetric; flag is raster noise)
circle - verified
triangle - fixed: same body as alert-triangle (was 0.9 low)
hexagon - verified (flats on 3.5/20.5, optically matches circle)
more-horizontal - verified (spacing 7, 7)
more-vertical - verified
grid - verified (cells 6/6/6; "heavy" is inherent to a 3x3 table)
layout-grid - verified (gaps 3.5 both ways)
list - verified (row spacing 6; bbox +0.1)
list-checks - fixed: ticks were 0.25 low against their lines; now centred on y 7 / 17, icon bbox centred
list-ordered - fixed: "2" was 6.5 tall and 0.25 off its line; both numerals now 6 tall centred on their lines, "1" stem over the "2" centre, column starts at x 3 like list-checks (bbox centred)
layout-sidebar - verified
layout-dashboard - fixed: gaps were 3 across / 3.5 down; columns now 7.25 wide so all gaps are 3.5 (= layout-grid)
layout-columns - verified
layout-rows - verified
filter - verified (bbox +0.25 geometric: top-heavy funnel, mass -1.4, a centred bbox would look high)
sliders-horizontal - verified (tracks 6 apart, knob padding even)
sliders-vertical - verified (exact rotation of horizontal)
toggle-left - verified (knob padding 2 on all sides; exact symmetry)
toggle-right - verified
eye - verified
eye-off - fixed: slash 3.5-20.5 -> 3-21, same slash as bell-off and every other *-off icon
zoom-in - verified (same lens/handle as search; plus 6 wide, 4.5 clear of the rim)
zoom-out - verified
maximize - verified
minimize - verified
external-link - fixed: head legs 6.25 -> 5 (c_arrows small diagonal size)
link - verified
unlink - verified
log-in - fixed: arrowhead 4.5 -> 4.95 leg (c_arrows small head)
log-out - fixed: arrowhead 4.5 -> 4.95 leg (mirror of log-in kept)
power - verified (exactly symmetric; near-sym flag is raster noise)
trash - fixed: body bottom 21.5 -> 21.25 (bbox +0.3 -> +0.15), body rebuilt with rpoly so the bottom fillets are exactly tangent
pencil - fixed: was 0.55 up-right of centre; moved (-0.5,+0.5), now centred
copy - verified
clipboard - verified
clipboard-check - verified (tick centred in the area below the clip)
bookmark - fixed: sat 0.4 high (tail fillets eat height); tails 21 -> 21.75, notch 16.75 -> 17.5 (same notch depth), now centred
bookmark-check - fixed: same body; tick moved down 0.5 to the centre of the flat part
flag - fixed: shifted (-0.25,-0.25); pole at x 4.75 renders crisper, bbox +0.5/+0.4 -> +0.25/+0.2 (pole-left weight keeps a slight right bias)
tag - fixed: hugged the top-left (bbox -0.45/-0.4); body extended to (12,3)/(21.5,12.5)/(12.5,21.5)/(3,12), bbox -0.2/-0.15
pin - verified
share - fixed: bbox was 0.5 low and head legs (4) a third size; box 9-21.5, arrow tip 2.5, small 4.95 head; head legs end exactly 3 above the box opening; bbox centred
share-nodes - verified (mass-drift = two nodes on the right; bbox centred)
upload - verified
refresh-ccw - verified (mirror of refresh-cw)
rotate-cw - fixed: was +0.4/-0.55 off centre; arc centre (11.75,13.25) -> (11.25,13.75), now centred; arc head = refresh-cw (4.25)
rotate-ccw - fixed: mirror of rotate-cw
undo - fixed: arrowhead 4.5 -> 4.95 (c_arrows small head)
redo - fixed: mirror of undo
loader - verified (8 spokes, exact)
history - fixed: arc r9 with a 3.5 head poked out to x 1.3 (bbox -0.5); now the refresh-ccw arc (r8.5, head 4.25) + the same hands, centred
bell-off - verified (bell = core bell; slash 3-21)
bell-ring - verified (ring arcs exactly mirrored, 3 clear of the bell)
star-half - verified (core star + left half solid; offgrid = the 12.02 clip seam, intended)
thumbs-up - fixed: moved (+0.25,+0.25), bbox -0.3/-0.2 -> 0/0
thumbs-down - fixed: flipy of the corrected thumbs-up
smile - verified (eyes 9.5, mouth band 14-16)
frown - fixed: mouth band was 14.5-16.5, now 14-16 like smile
sparkles - verified
zap - fixed: flagged small (15.6x16.4, the r1 acute tips ate 2.5 of height); new point-symmetric bolt with flats on y 10/14, tip radius 0.75: 16.6x18.4, centred
award - fixed: ribbon top y 14.4 -> 14.5 (off-grid seam)
trophy - verified (bbox +0.25)
crown - fixed: sat 0.85 low; points raised 0.75 (body 0.25 taller), base 16.5, bar 20 (gap 3.5 kept), bbox +0.2
gift - verified (bbox +0.25 geometric)
rocket - verified (offgrid = 45 deg rotation)
target - verified (ring gaps 4/4)
lightbulb - fixed: sat 0.45 high; bulb, neck and base moved down 0.5, now centred
puzzle - verified (mass-drift = knobs top/right)
command - verified (exact)
circle-dot - verified

Arrowhead system in b_interface: straight shafts use HSL = 3.5*sqrt2 (c_arrows small head);
arcs use ARCH = 4.25 (= a_core refresh-cw). Change both constants together if the lead
unifies arc heads with c_arrows small.

## arrows

# Round 3 geometry log: c_arrows (53) + d_comms (45)

Notes that apply to many lines:
- "near-sym" flags on exactly symmetric geometry (arrow-left, arrow-left-right, move, *-to-line,
  navigation-north) come from audit.py mirroring about the raster ink box, which can land 1 px off
  the true axis. The coordinates are exactly mirrored. These are audit artifacts.
- "mass-drift" on arrows means the head side is heavier. That is expected, and the arrows stay
  centred on their ink box, as a_core arrow-right does.
- Arrowheads: big = legs 6.5 x 6.5 (single arrows, corners, to-line, double), small = 3.5 x 3.5
  (compound icons), diagonal = axis-aligned legs 9.25 / 5. All are 45 degrees.

## c_arrows
arrow-left - verified: a_core arrow-right rotated; ink box centred
arrow-up - verified
arrow-down - verified
arrow-up-right - fixed: centred on (12,12) (was 0.25 down-left); shaft kept 17.7 long (straight arrows 16). A pure 45-degree rotation reads ~10% smaller, so this is optical compensation
arrow-up-left - fixed: same as arrow-up-right (rotation of the shared DIAG)
arrow-down-right - fixed: same as arrow-up-right
arrow-down-left - fixed: same as arrow-up-right
chevron-left - verified: a_core chevron rotated; ink box 0.25 toward the tip = mass-centred, as in a_core
chevron-up - verified (as chevron-left)
chevron-down - verified (as chevron-left)
chevrons-right - verified: legs 5.5, 6.5 apart, centred
chevrons-left - verified
chevrons-up - verified
chevrons-down - verified
chevrons-up-down - fixed: chevron legs 5 -> 5.5 to match chevrons-* (inner gap 5)
chevron-first - verified: single-chevron size, bar 13 tall = chevron height, bar-to-tip gap 4.5 = arrow-*-to-line; ink box centred
chevron-last - verified (mirror)
caret-down - verified: 16 x 8 triangle; ink box 0.5 toward the tip on purpose (optical centring between box centre and centroid, same direction as e_media play +0.85)
caret-up - verified (rotation)
caret-left - verified (rotation)
caret-right - verified (rotation)
arrow-left-right - verified: big heads, 3..21, centred
arrow-up-down - verified
arrows-swap - verified: 16-long shafts, small heads, lines 9 apart, centred
arrow-circle-right - verified: r10 keyline; arrow 7..17 with small head is about the size of the plus-circle and check-circle marks
arrow-circle-left - verified
arrow-circle-up - verified
arrow-circle-down - verified
corner-down-right - verified: r5 turn, big head; 0.25 off-centre in x is within tolerance and keeps the stems on .5
corner-down-left - verified (flip)
corner-up-right - verified (flip)
corner-up-left - verified (flip)
move - verified: four small heads, exact 90-degree rotations
shuffle - verified: crossing is top/bottom mirrored; the gap in the under-path is the intended "near-sym" asymmetry
repeat - verified: exact 180-degree point symmetry, r3.5 corners, small heads
repeat-once - verified: "1" centred between the rails (3.25 clear above and below)
arrow-big-up - verified: 45-degree head 17.5 wide, shaft 7; filled centroid 12.14 = ink-box centre
arrow-big-down - verified (rotation)
arrow-up-to-line - verified: bar 16 wide over a 13-wide head, gap 4.5; ink box 0.25 toward the tail on purpose (heavy bar side)
arrow-down-to-line - verified (rotation)
arrow-left-to-line - verified (rotation)
arrow-right-to-line - verified (rotation)
trending-up - verified: all segments 45 degrees, small diagonal head, centred
trending-down - verified (flip)
navigation - fixed: moved (-0.75,+0.75). The rounded acute side corners left the ink box 0.9 off-centre up-right; it is now +0.15/-0.2 (slightly tip-ward, optical). Kite still exactly symmetric about x+y=24
navigation-north - verified: symmetric kite, same proportions and radii as navigation
compass - fixed: needle enlarged 10% (tips at r7.8, waist 5.7), same 0.36 waist ratio, to match the size of other circle-icon contents; gap to the ring is still >= 1.6 at width 2
locate - verified: r7.5 ring, r3 centre, ticks meet the ring, centred
crosshair - verified: r10 ring, four equal ticks; filled knock-outs equal
merge - verified: S-curves mirror exactly, small head, centred
split - verified: same curve as merge; ink box 0.25 low on purpose (two heads at the top are heavy)
sort-asc - verified: bars 2.5 / 4.75 / 7 (equal 2.25 steps), 6 apart; ink box 0.25 right on purpose (arrow side is heavy)
sort-desc - verified (mirror of the steps)

## d_comms
mail - verified: landscape keyline 20 x 15 rx 2.5, flap symmetric
mail-open - verified: symmetric; the pocket is shorter than mail so the open flap fits; inner V slope close to mail's flap
mails - fixed: front envelope now 17 x 13 (mail proportions), back = front moved exactly (-3,-3) (was 3 / 3.5 and a short back); whole icon centred (was +0.25,+0.3)
mail-check - fixed: outline trim balanced around the badge (ends at y13 / x11.75, both ~6.4 from (18,18); was 7.2 vs 6.2); filled clearance 2.75 -> 3.75 (the check almost touched the body at 1.25). Ink box is +0.4 low only because of the shared badge at (18,18)
mail-plus - fixed: as mail-check. The ink box is +0.75 low because of the shared plus badge below the envelope. This is the pack's badge convention, not an error
inbox - verified: symmetric tray, 18 x 17, centred
send - fixed: moved (-1,+1) to centre the ink box (was +1.05,-1.05; rounded acute corners). Fold line moved with it
paperclip - redrawn legs: they were at 8 / 13.5 / 15.5 (inner leg only 2 from the outer = touching at width 2). Now 8 / 12 / 15.5 (gaps 4 and 3.5), loops r3.75 / r2, scale 1.1, ink box centred (was -0.3,-0.9)
message-circle - verified: r9.25 bubble with tail, centred within 0.25
message-square - verified: 18 x 13.5 body rx 2.5, tail slope 3:4
messages - fixed: both bubbles now 13.5 x 9.5 (were 13 x 9 front and 13.5 x 10.5 back); front tail uses the message-square slope; gaps to the back bubble stay 3
message-dots - verified: dots 4.25 apart, centred in the body (y 10.25)
message-plus - verified: plus centred in the body
phone - fixed: handset moved (-0.5,+0.5) by placing its corner at (18,6) (was 18.5,5.5). The ear was touching the 1 px safe border (ink y 1.25); the ink box is now +0.5/-0.45 (mass-centred handset, optical). Handset is identical in all phone-*
phone-call - fixed: same handset; waves moved with it (centre 13,11); gaps to the ear / mouth 3.25
phone-incoming - fixed: same handset; arrow moved with it
phone-outgoing - fixed: same handset; arrow moved with it
phone-missed - fixed: same handset; x moved with it
phone-off - fixed: same handset; slash still through (12,12)
voicemail - verified: two r4.25 reels, mirrored, joining line tangent
megaphone - fixed: moved up 0.5 (ink box was +0.5 low); horn mirrored about its axis; horizontals stay on .5
rss - fixed: moved (+0.5,-0.5) toward the empty corner (ink box was -0.4,+0.4); dot / arc / arc spacing equal (7)
broadcast - verified: mirrored arcs 4 apart, centred
reply - verified: r9 curve, small head (compound-size head fits the composition)
reply-all - fixed: uses exactly reply's r9 curve and end (was r8 with a 2-long tail stub); heads 5 apart
forward - verified: mirror of reply
at-sign - verified: r4 bowl, stem on the bowl edge, r9 outer arc, centred
hash - verified: exact 180-degree point symmetry, bars 6 apart, italic offset 0.5 on purpose
quote - verified: hook thickness 3.25 everywhere, marks 3 apart; ink box 0.2 high while the mass is centred (heavy blocks at the bottom)
languages - verified: A symmetric (bar centred on the apex), centred
contact-book - verified: portrait 15 x 20; tabs 5 apart, symmetric about 12; portrait centred on the book
id-badge - verified: portrait keyline; slot, head and shoulders spaced 3
user-plus - fixed: badge clearance 4.5 -> 3.75 (shared BADGE_R with mail-*); outline trim ~6.4 from the badge, as mail. Person = `user` scaled 0.85 exactly (identical proportions). Its off-grid stubs come from that exact scale and are kept on purpose. Ink box -0.45 because of the badge
user-minus - fixed: as user-plus
user-check - fixed: as user-plus
user-x - fixed: as user-plus (ink box -0.7 because the shared x badge is smaller, s 2.5)
user-search - fixed: magnifier made the same size as k_dev database-search (lens r2.5, handle to 21.25; was r3.25 to 21.5, bigger than a badge)
user-circle - verified: head r3.25 and shoulders mirrored; the off-grid flag is the hidden filled-only hole area (offset 0.3), which is not visible
user-square - verified: same head as user-circle, shoulders meet the frame (same hidden-area note)
user-group - fixed: the front person was small-headed (head 5.5 : shoulders 13). It now uses user's ratio (6.5 : 11.5) and a head gap of 2.75. Side shoulders start 3 from the head. Ink box +0.35 low while the mass is -1.0 (heads on top, optical)
baby - verified: r8 face, features symmetric; the curl is the intended asymmetry (near-sym-lr)
hand-wave - fixed: hand moved (+0.5,-0.5) and waves up 0.5; the ink box was -0.3,+0.65 and the palm was 0.35 from the bottom edge. Finger lengths and the palm ratio (middle finger 0.95 of the palm) are fine
handshake - fixed: forearms both 4.5 thick (right was 4); fingertips at equal steps with equal notches (were 0.57 / 0.42); finger separators equal length; finger width ~3 = hand-wave fingers
heart-handshake - verified: heart = a_core heart exactly, clasp knock-outs inset
party-popper - fixed: whole icon moved (-0.25,+0.5) to centre the ink box (was +0.2,-0.45); the cone is symmetric about its 45-degree axis, the band is parallel to the base

## Families compared side by side (family.py)
all arrow-*, chevron(s)-*, caret-*, corner-*, *-to-line, arrow-big-*, sort-*, trending-*, the
arrow-circle family vs a_core check-circle / x-circle / info / b_interface plus-circle / e_media
play-circle, navigation and send, the mail family, message bubbles, phone-*, user-* vs a_core user
and users, reply / reply-all / forward, hand-wave / handshake / heart-handshake: consistent.

## media

# Round 3 geometry log: e_media (46) + f_files (63)

Rules used for the transport triangles: one triangle shape (depth/height ~0.79, tip about 65 deg) and one
optical-centring rule: the ink box sits right of centre and the area centroid left of it, with their midpoint
at about +0.1..0.25 (play: box +1.00 / centroid -0.53). Audit "off-centre" on play / fast-forward / rewind is this
intentional shift. Audit near-sym-tb flags of 1-3 % on exactly symmetric shapes (stop, live, film, focus, video,
heading, scan, frame, text-cursor, indent/outdent) are raster artefacts: a whole-canvas mirror test gives < 1 %
left-right and the geometry is mirrored exactly.

## e_media
play - fixed: enlarged (17 -> 19 tall, ink 15.4 -> 17.2) to sit with pause/stop; same 0.79 shape as the family; optical shift kept and documented (box +1.00, centroid -0.53)
pause - verified (bars 4.5 x 17, gap 4)
stop - fixed: square 16 -> 15 so it no longer looks bigger than play (square < triangle compensation)
play-circle - fixed: triangle reshaped to the play proportions (back 9, tip 17.25, 10.5 tall) and positioned by the same optical rule
pause-circle - fixed: bars lengthened 7 -> 8 to match the triangle/square in the circle
stop-circle - fixed: square 6.5 -> 7 (rx 1.5), same ratio to the triangle as stop:play
skip-forward - fixed: triangle reshaped to the family 0.79 shape (was 0.70), bar moved to keep a 4 gap; box centred (+0.15)
skip-back - fixed: mirror of skip-forward
fast-forward - fixed: was shifted LEFT (box -0.55, centroid -1.6); triangles reshaped to the family shape (13 tall, 9.75 deep) and moved right by the play rule (box +0.60, centroid -0.41)
rewind - fixed: mirror of fast-forward
volume - fixed: speaker now identical and in the same place in all four volume icons (was moved +4.5); off-centre by design (set is centred as a whole)
volume-low - fixed: same speaker/position (was moved +2); inner wave unchanged (r4.5); off-centre by design as above
volume-high - fixed: outer wave r8.5 -> r9 (equal 4.5 steps), whole set shifted +0.5 so speaker+outer wave span 2.25..21.75 (was -0.8)
volume-x - fixed: same speaker; x moved to 16..21 so its right edge matches the outer wave; centred
mic - verified (capsule 7x12, cradle r7 with 3.5 clearance; geometry exactly symmetric, 1.2 % is raster)
mic-off - verified (same mic + standard slash)
headphones - fixed: moved up 0.75 (box was +0.75 low); band r8.5 same as headset
headset - fixed: mic dot centred on x 12 (was 12.25), boom end adjusted; asymmetry is the boom
speaker - verified (portrait 15x20, woofer/tweeter centred, >= 3.75 padding)
music - fixed: shifted (+0.25, -0.25) toward centre (box was -0.45/+0.35); mass right is the second note head
music-note - verified (centred box; mass low-left is the note head)
disc - verified (asymmetry is the highlight arc)
record - verified (heavy by design: big dot)
radio - fixed: text lines extended 18 -> 19 so the dial/lines block has equal 3 padding both sides
podcast - fixed: capsule made concentric with the ring (centre 10.25), stem gap kept at 3
live - verified
film - verified (heavy by design; windows/perforations symmetric)
clapperboard - verified (box within 0.25)
tv - verified (45 deg antenna, landscape 20x14.5)
camera - verified (lens centred in body with 3.25 padding top/bottom)
camera-off - verified
camera-flip - fixed: arrow pair centred on the lens centre 13.5 (was 13.75); asymmetry is rotational by design
image - verified
images - verified (back offset 4/4, centred)
image-plus - verified (badge at 18,18 with clear)
aperture - fixed: hexagon radius 4.75 -> 4.62 so the two level blade edges sit exactly on y 8 and 16 (were off-grid 7.89/16.11)
focus - verified (corners identical to scan)
video - fixed: shifted +0.25 (box was -0.25)
video-off - fixed: same shift as video
cast - verified
airplay - fixed: shifted up 0.25 (box was +0.30)
subtitles - verified (caption lines centred left-right, low by design)
screen-share - fixed: arrowhead set to the c_arrows small size (legs 3.5 x 3.5, was 2.1)
audio-lines - fixed: levels were almost-but-not-quite mirrored (2.5/6.5/9/5/2); now exactly symmetric 2.5/6/9/6/2.5
waveform - fixed: was 1.5 too high (box -1.5); extremes rebalanced (6.5..17.5) so the wave is centred
list-music - fixed: shifted (-0.25, -0.25) (box was +0.25/+0.20)

## f_files
file - verified (shared doc)
file-text - fixed: lines moved to y 10.5/14.5/18.5 (centred on MY 14.5 like the other marks, was 13) and the stub first line lengthened 2.5 -> 4
file-plus - verified (6x6 at 12,14.5)
file-minus - verified
file-check - fixed: long leg made exactly 45 deg and the tick centred (12, 14.6)
file-x - verified
file-search - verified (7x7 centred)
file-code - verified (45 deg chevrons, 8x5 centred)
file-image - fixed: ridges made 45 deg like `image` with level ends, sun r1.25 -> 1.5, mark centred on 14.5 (was 14.1)
file-audio - fixed: moved down 0.25 to centre on 14.5
file-video - fixed: triangle given the play proportions (0.81) and the play optical shift
file-archive - verified (zip column left of the fold by design, 3.5 padding top and bottom)
file-spreadsheet - verified
file-lock - verified
file-down - fixed: arrowhead set to the c_arrows small size (legs 3.5), shaft 10.75..18.25 centred on 14.5
files - fixed: shifted -0.25 (box was +0.40)
folder - verified (shared FOLDER; its off-grid tab is in _shared, see report)
folder-plus - verified
folder-minus - verified
folder-check - fixed: tick same shape/45 deg as file-check, centred on FY 13.5
folder-open - fixed: flap made a true parallelogram (sides were 3.75 and 3.5 in 9.5); tab identical to FOLDER
folders - fixed: redrawn as two copies of the shared FOLDER at 3/4 scale (identical tab and 18:16 proportion); old front folder was squat (14.5x10.5) with a hand-drawn tab
archive - fixed: shifted up 0.25 (box was +0.30)
save - verified (shutter offset left to clear the chamfer, by design)
notebook - verified (rings symmetric; cover lines in upper half by design)
book - verified (spine asymmetry by design)
book-open - fixed: shifted up 0.5 (box was +0.55)
library - verified (heavy by design: three solid books)
newspaper - verified (content centred in page)
sticky-note - verified
clipboard-list - verified (items centred under the clip)
signature - fixed: shifted up 0.25 (box was +0.40), baseline now on y 20.5
bold - verified (cap height 15, baseline 19.5)
italic - verified (point-symmetric, 16.7 deg slant)
underline - verified (cap height 15; letter raised so letter + bar block is centred)
strikethrough - verified (cap height 15)
type - verified (cap height 15)
heading - verified (cap height 15 like bold/italic/type; "small" flag is letter width 12, ink height 16.4 same as the others)
align-left - verified (lines 18 / 12, spacing 5)
align-center - fixed: short lines 11 -> 12 long to match align-left/right
align-right - verified
align-justify - verified
indent - verified (45 deg chevron centred between lines 2-3)
outdent - verified
pilcrow - fixed: top bar no longer overhangs the right stem; glyph re-centred (+1)
superscript - fixed: x on the cap baseline 19.5, pair centred (box was -0.25/-0.65)
subscript - fixed: pair centred (box was -0.25/+0.90)
text-cursor - verified
highlighter - fixed: moved up 0.5 with its base line (box was +0.55 low)
eraser - fixed: was 1.95 right of centre; body 8x17 -> 8x16, re-centred, erased line 9..19
pen-tool - verified (exactly symmetric)
brush - fixed: was +1.3/-1.3 off-centre and small (16.6); scaled 1.1 and centred like pencil (18.1)
paint-bucket - fixed: was +0.70/+1.00 off-centre; shifted (-0.75, -1)
palette - verified
pipette - fixed: was +1.4/-1.4 off-centre and small (14.6); tube/bulb lengthened, scaled 1.1, centred like pencil (18.2)
ruler - verified (45 deg, centred)
scissors - fixed: shifted +0.5 (box was -0.40); mass left is the handles
crop - verified
scan - verified (corners identical to focus)
wand - fixed: shifted (-0.5, +0.5) (box was +0.50/-0.40, sparkle reached x 22.75)
layers - fixed: edges set to isometric 30 deg (rise 5.5 over 9.5, was 5.25 = 28.9 deg); layers stay 4 apart
frame - verified
shapes - fixed: shifted up 0.5 (box was +0.45)

## Remaining audit flags (all intentional)
play / fast-forward / rewind off-centre: optical centring rule above. volume / volume-low off-centre: shared speaker
position, set centred as a whole. mass-drift on music, music-note, radio, podcast, list-music, archive, signature,
underline, type, pilcrow, align-left/right, brush, palette, scissors, wand, shapes, folder-open: the heavy part of an
asymmetric object, box centred. heavy (record, film, aperture, library) and light (italic, type, text-cursor, music-note)
are inherent to the subject. offgrid on folder-*: from the shared FOLDER path in _shared.py.

## tech

# Round 3 geometry log: g_tech (60) + h_commerce (47)

Tools: audit.py before/after (saved in /tmp/rv3_tech/audit_*0.txt), review.py on both modules, family.py sheets for
devices, storage/cloud, charts, git/code, money/cards, currency glyphs (vs f_files bold/heading), locks/shields.
Final: review.py prints no "!!" for either module; remaining audit flags are explained below.

## g_tech
monitor - verified: 20x13.5 screen rx2.5, stand 4, base 9 centred (reference for the device family)
laptop - fixed: screen 16x12 rx2 -> 16x11 rx2.5 (ratio 1.45, matches monitor 1.48 and container radius), base y20 -> 19.5 so content stays centred
smartphone - verified: 13x20 rx2.5, home bar 3.5 above bottom (near-sym-tb = home bar)
tablet - fixed: 17x20 -> 16x20 (was nearly square; now 4:5, clearly wider than phone, same rx and dot position)
smartwatch - verified: 13x12 rx3.5 body, straps mirrored exactly (near-sym-lr = clock hands)
keyboard - verified: 20x15 landscape, key rows 3.75 apart, keys 4 apart, content centred
mouse - verified: 12x19 r6, wheel centred (near-sym-lr 3.8% is raster AA of the r6 ends; geometry exactly symmetric)
printer - verified: tray/body/paper symmetric, body 19 wide
server - verified (dimensions unchanged): units 19x8 rx2.5 at y2.5/13.5, slot 6.5-10, dot 17.5 (near-sym = slot vs dot)
database - fixed: middle band y12 -> 11.75 so the two bands are equal (6.25/6.25, were 6.5/6.0); top/bottom ellipses unchanged
hard-drive - verified: 19 wide like server, slot+dot same as server, divider at 12.5 with slot centred below
cpu - verified: 14x14 body, pins 3 apart, symmetric
usb - verified: stem on x12; bbox -0.2 x because the round end (left) and square end (right) differ; stem kept centred
battery - verified: 17x12 body + terminal, charge area padding 3.5 all round
battery-low - verified: same bar geometry (mass-drift = bar on the left, intended)
battery-full - verified
battery-charging - fixed: bolt moved 0.25 left so it is centred in the cell interior (x10.5), was 10.75
plug - verified: prongs/body/cord symmetric (mass up = body, intended)
wifi - fixed: fan centre y19.5 -> 19 (bbox was +1.0 low); now bbox +0.5 / mass -1.15: a fan narrowing to a point sits slightly low on purpose (same reasoning as an optically centred triangle)
wifi-off - fixed: follows wifi (shared _wifi); slash unchanged, centred
bluetooth - fixed: arm tips 7.25/16.75 -> 7.5/16.5 (true 45 deg legs), left ends 6.5 -> 7 so the diagonals cross on the stem; bbox now exactly centred
signal - fixed: bar heights 3/7/11/15.5 -> 4/8/12/16 (equal 4 steps), bars now centred vertically (mass-drift = rising bars, intended)
antenna - fixed: crossbar ends 9.5/14.5 -> 9.75/14.25 so they meet the legs instead of overshooting; bbox +0.5 balanced by mass -0.5 (arcs on top), kept
router - fixed: moved up 0.5 (bbox was +0.5); arcs and box keep their spacing (mass-drift = solid box at the bottom)
gamepad - fixed: face buttons centred on the d-pad's y (were 0.25 low), whole icon up 0.5 (bbox was +0.5)
cloud - verified: _shared cloud_el (see report for its small offset)
cloud-upload - verified: arrow 9.5-16 on x12, same as download
cloud-download - verified
cloud-off - verified
terminal - verified: 20x16 window rx2.5, prompt + cursor line centred both ways
code - verified: 45 deg chevrons, full width (light = line icon)
braces - verified: exact mirror, ends symmetric about y12
git-branch - verified (dimensions unchanged): nodes r3 at 6/18 x 5.5/18.5, trunk 8.5-15.5, curve meets node edge
git-commit - verified (light = line icon)
git-merge - verified: curve starts on the node edge and ends on the bottom-right node edge
git-pull-request - verified: arrow tip 3 clear of the node, size-3 head
bug - fixed: lower legs start 18.75 -> 18.5 so both slanted legs share the same angle and length (mass-drift = body)
qr-code - verified: finders 7.5 rx1.75, data squares align with the finder outer edge (heavy = it's a QR)
barcode - verified: symmetric bar rhythm (heavy = it's a barcode)
webhook - verified: 120 deg rotational symmetry about the hub (12,13.25); bbox -0.6 / mass +1.25 straddle centre like an upward triangle, intended
binary - fixed: the two "1"s now sit 0.5 right of the "0" above/below them in both columns (were inconsistent: -0.5 and 0), bbox now centred
bar-chart - fixed: bars x8/13/18 -> 7/12/17 and base 17.5 -> 17, so gap to y-axis = gap to x-axis = 4 and bars are evenly placed in the frame
bar-chart-horizontal - fixed: bars start x6.5 -> 7 (gap 4, mirrors bar-chart)
line-chart - verified: same frame, starts at x7 like the other charts
area-chart - fixed: base 17.5 -> 17 to sit on the same baseline as bar-chart
scatter-chart - verified: same frame, dots within the same plot area
pie-chart - verified: r9 3/4 piece + offset r8 quarter, centred
activity - fixed: zigzag made point-symmetric (baseline 12.5 -> 12, all three slopes equal ~70 deg, flats equal 5 each side)
gauge - fixed: dial + needle moved down 1 so the dial group is centred in the circle (was sitting high)
table - verified: 3 equal columns, header + 2 equal rows
candlestick - verified: two candles mirrored about x12, bodies rx1.5
presentation - fixed: board radius 2 -> 2.5 (container), whole icon up 0.5 (bbox was +0.75)
kanban - verified: columns 4 apart, content centred in the 18 square
funnel - fixed: three bands made equal (5.5 each, were 5.5/5.5/5.0) and the shape centred (3.75..20.25)
monitor-smartphone - fixed: monitor 17x11.5 -> 16x11.5 with the stand under its centre (was 2 units left of centre), base 7-13, phone 6x13 with 3 clear of the base; bbox centred
sd-card - verified: portrait 15x20 with 45 deg cut, contacts 3 apart
mouse-pointer - fixed: pointer enlarged ~15% (was 'small', 12.7x15.3 ink -> 14.8x17.7) and recentred; bbox +0.3 x on purpose (mass is on the long left edge)
cursor-click - fixed: rebuilt around one ray centre (10.5,9.5) with equal ray lengths (orth 4-6.5, diag 3-4.5); small pointer = new pointer x0.62; bbox was -1.6/-1.05, now -0.25/0
satellite - verified: panels mirrored, rotated exactly 45 deg
bot - fixed: eyes/mouth up 0.5 so the face is centred in the head (was low); ears centred on the head

## h_commerce
shopping-cart - fixed: whole cart 0.5 right (bbox was -0.75), wheels moved to sit symmetrically under the basket floor
shopping-bag - verified: symmetric, handle r3.5, smile centred
shopping-basket - fixed: moved down 0.5 (bbox was -0.6); slats stay centred in the basket (mass-drift = solid basket vs thin handles)
store - verified: awning scallops and door symmetric
credit-card - fixed: 20x15 -> 20x14 (closer to a real card's proportion, within the landscape keyline); stripe/number line kept
wallet - fixed: body 18.5 -> 19 wide so it is centred, clasp moved down 0.5 to the body's middle (mass-drift = clasp side)
banknote - verified: 20x13, medallion and dots centred
coins - fixed: both coins the same size (r6 + r6.5 -> r6.25 + r6.25), pair centred (was +0.2)
receipt - verified: lines 4 apart, centred (near-sym-lr = shorter last line)
dollar-sign - fixed: S body raised to the pack's glyph cap height 4.5-19.5 (was 6.5-18.5, looked short); stem overshoot 2
euro - fixed: wide circular C (16.3 ink) -> elliptical C 6x7.5 (0.8 of cap), cap 4.5-19.5, bars 4 apart overshooting by 2; 'small' flag = cap height shared with f_files text glyphs
pound - fixed: cap height 3.75-20.5 -> 4.5-19.5, recentred (was -0.25/+0.5)
yen - fixed: was 3-21 (taller than the other glyphs) -> 4.5-19.5, bars 4 apart; 'small' = shared glyph cap height
bitcoin - fixed: B body 5.5-18.5 -> cap 4.5-19.5 with lobes r3.75, ticks overshoot 2 (same as the dollar stem)
percent - fixed: circles r2.5 -> r2.75 at 6.75/17.25 (was flagged small; now 17.4 ink, the same size as the currency glyph stems)
piggy-bank - fixed: moved up 1 (bbox was +1.0)
calculator - fixed: first key row 13.25 -> 13.5 (gap display-to-keys now equals padding; rows 4 apart)
ticket - verified: 20x14, notches symmetric, perforation dots 3.5 apart (near-sym = stub)
badge-percent - verified: 16-point badge exactly symmetric (near-sym flags = diagonal % mark)
badge-check - fixed: check given true 45 deg legs (long leg was 46 deg) and centred at y12
truck - verified: wheels/cab proportions fine, bbox within 0.15
box - verified: rounded hexagon, edges meet at centre
package - verified: strap joins the midpoints of opposite top edges (near-sym-lr = strap)
package-check - verified: trimmed outline, badge at (18,18)
landmark - verified: equal 3.25 gaps roof-columns-base, columns 4 apart, ~30 deg roof
briefcase - verified
hand-coins - fixed: moved 0.5 right, 0.25 up (bbox was -0.7/+0.3); coin above palm unchanged (mass-drift = hand at bottom)
gem - fixed: moved down 0.25 (the sharp rounded tip made it sit high, bbox -0.3); mass-drift = crown, intended
safe - fixed: dial moved right 0.5 so hinge-to-wall and dial-to-wall padding are equal (4.25) and content is centred
scale - verified: pans mirrored, post centred
lock - verified: 17x11.5 body rx2.5, shackle r4.5 centred
unlock - verified: same body/shackle (near-sym-lr = open shackle)
lock-keyhole - verified: keyhole centred in the body
key - verified: teeth 3.75 apart (mass-drift = bow on the left)
key-round - fixed: the stepped bit did not meet the shaft (0.7 off) and read as a notch; now two teeth perpendicular to the 45 deg shaft, 3.5 apart
password - verified
shield - verified: SHIELD symmetric, 16x19
shield-check - fixed: same 45 deg check as badge-check, centred on the shield's optical centre (11.75)
shield-alert - verified
shield-off - verified
shield-user - fixed: person scale 0.48 -> 0.5 and raised 0.5 (was low, and off-grid coordinates); now on the 0.25 grid
fingerprint - fixed: outer ridge r10 -> 10.5 so ridge spacing is even (3.5/3.5/3.5, outer was 3)
scan-face - fixed: eyes/mouth up 0.75 (face was 1 low inside the brackets)
id-card - fixed: 20x14 like credit-card; person redrawn at the user's head:shoulder ratio (head was too big and almost touched the shoulders), text lines aligned to head/shoulders and content centred
siren - verified: rays all 9.2-11 from the dome centre (near-sym-lr = highlight)
ban - verified
tags - fixed: moved down 0.5 (bbox was -0.6); front/back tag edges parallel at 45 deg, 3 apart

## places

# Round 3 log: places (icons/i_places.py, icons/j_life.py)

Tools: audit.py (before: /tmp/rv3_places/audit_*0.txt), family.py side-by-side renders, review.py close-ups.
Final: review.py prints no "!!" for either module; sheet.py 0 issues; audit has no off-centre / offgrid /
small / light flags left. Remaining flags are explained per icon below (mass-drift = intrinsic shape,
near-sym = intentional asymmetric detail or antialiasing on exactly symmetric geometry).

## i_places (54)
sun - verified (core r4.5, rays gap 3 / length 2.25, exactly symmetric)
moon - fixed: crescent re-centred (bbox was -0.8 / +0.75 off); shape unchanged
moon-star - verified
cloud-sun - fixed: front cloud dy 5 -> 4.99 so its flat bottom is on 21.75 (was off-grid 21.76); mass-drift intrinsic
cloud-moon - fixed: same front-cloud fix as cloud-sun; mass-drift intrinsic
cloud-rain - fixed: shared precipitation cloud dy -3.25 -> -3.35 so its flat bottom is crisp on 14.25 (was 14.35); lines verified (slant 0.1875, gap 3.25)
cloud-drizzle - fixed: dashes of the two rows were 1.6 apart and merged at width 2; restaggered 3 + 2 short dashes (same slant as rain) so nearest ends are >= 3 apart; shared cloud fix
cloud-snow - fixed: shared cloud fix; dot rows 17.75/21 -> 18/21.25 to keep it centred (gap 3.75 from cloud)
cloud-hail - fixed: shared cloud fix only; stones verified (gap >= 3)
cloud-lightning - fixed: shared cloud fix (bolt starts on the new crisp bottom)
cloud-fog - fixed: fog lines 17.75/21.25 -> 18/21.5 (crisp, centred); shared cloud fix; mass-drift = intended offset lines
wind - fixed: moved down 1 (bbox was 1.25 high); line spacing 4 verified
snowflake - verified (exact 60-degree symmetry)
thermometer - fixed: moved left 1 (bbox was +0.95 right); mass-drift = tube left of the scale ticks (intended)
droplet - verified (mass-drift intrinsic to a drop)
umbrella - fixed: moved down 0.5 (bbox was 0.4 high)
rainbow - fixed: arc centre y 17 -> 16.75 (bbox +0.25); band gaps 3.25 verified
sunrise - fixed: horizon 19 -> 20 (bbox was 1.0 high); arrowhead was a one-off 3.25 leg, now the c_arrows small head (offset 3.5, 45-degree legs)
sunset - fixed: same as sunrise
leaf - verified (exactly symmetric about its 45-degree axis; stem gives the intended -0.5/+0.5)
tree - fixed: the two tiers had different side slopes (52 vs 55 deg); now one slope, notch 2.5 each side, symmetric
flower - fixed: the petal union left a tiny inner loop around the centre ring (outline centre read as a blob); union now includes a centre disc; stem started 1.8 below the head and now joins it
sprout - fixed: moved up 1 (bbox was +1.0 low); +0.25 x from the larger right leaf is intended
mountain - fixed: moved up 1 (bbox +1.05 low); snow-cap zigzag redone as a W symmetric about the peak, meeting both slopes, 2.5 deep so it no longer clogs at width 2; filled knock-out kept off the silhouette edge
waves - verified (spacing 5.5, identical waves)
flame - verified
map - verified
map-pin - verified (mass-drift intrinsic)
map-pin-plus - verified (plus centred on the pin's circle centre)
globe - verified ("heavy" is intrinsic: ring + lens + equator; lens gap 6 from ring)
route - verified (exact 180-degree rotational symmetry, line spacing 7)
signpost - fixed: arrow tips were 42.5 deg, now exact 45; boards remain mirror images
building - verified
building-2 - verified
car - fixed: centred (bbox was +1.05 low). Wheels identical to bus (wheel() takes a base y); car is 3 units shorter than the bus so it is centred rather than sharing the bus ground line (wheels end 1 higher)
bus - verified ("heavy" from windscreen + mirrors, intrinsic; lights/wheels symmetric)
train - verified (near-sym-lr 1.4 is antialiasing of the r4.5 corners; geometry exactly symmetric)
plane - fixed: centred (bbox was -0.9 / +0.9)
bike - fixed: frame had no seat tube; added bottom-bracket-to-seat tube, seat post and stem now collinear with the seat tube / fork, bottom bracket midway between the rims (2 from each), moved up 0.25
ship - verified (mass-drift = waves below)
anchor - verified
fuel - fixed: pump top 3 -> 2.5 (bbox +0.3 low)
parking - fixed: P moved left 0.5 (sat 1 right of centre; now between bbox and mass centre)
luggage - fixed: an upright wheeled case was drawn landscape (15 x 13); now portrait 13 x 14, handle 5 wide, stripes and wheels centred
tent - fixed: door edges made parallel to the tent sides; mass-drift intrinsic (triangle)
clock - verified (reference hands: 0.55r up, 0.4r at 30 deg); near-sym = hands
alarm-clock - fixed: hands were at 36 deg / 0.5r, now same angle and proportion as clock
timer - fixed: hand 0.5r -> 0.56r to match the clock family; near-sym = side button
hourglass - verified
calendar - fixed: body 17 -> 17.5 tall (bbox was 0.45 high) so the date area 10..21.5 is centred on 15.75 like the marks
calendar-days - fixed: shared body; dot rows 13.75/17.5 -> 13.75/17.75 (row spacing 4 = column spacing, centred)
calendar-check - fixed: shared body (check now centred in the date area)
calendar-plus - fixed: shared body (plus now centred)
calendar-x - fixed: shared body; x 4 -> 4.5 so it matches the plus / check optically

## j_life (31)
bed - fixed: moved up 0.5 (bbox +0.5 low); mass-drift = headboard (intrinsic)
bath - verified (mass-drift = tap, intrinsic)
sofa - fixed: moved up 0.5 (bbox +0.55 low)
lamp - fixed: stem stopped 0.5 short of the base line, now meets it
door - fixed: moved down 0.5 (bbox 0.45 high); ground line now 21.5 like hospital / building-2; near-sym = knob
coffee - fixed: moved down 1 (bbox was 1.2 high)
utensils - fixed: moved right 0.5 (bbox -0.5); mass-drift intrinsic
pizza - fixed: moved up 0.5 (bbox +0.75 low); near-sym = pepperoni
apple - fixed: bottom dimple was not mirror-symmetric (smooth-curve reflection put one control at 13.75 instead of 12.25); now exact mirror
wine - verified
cake - fixed: moved up 0.5 (bbox +0.75 low)
ice-cream - fixed: moved up 0.5 (bbox +0.65 low)
cookie - verified
heart-pulse - verified (heart identical to a_core)
stethoscope - fixed: moved (-0.5, +0.5) (bbox was +0.6 / -0.65)
pill - fixed: capsule length 18.5 -> 19 so it matches bandage
syringe - fixed: centred (bbox -0.9 / +0.9) by moving 0.75 along its axis
hospital - verified (mass-drift = door, intrinsic)
bandage - verified
brain - verified
dna - verified
accessibility - verified
glasses - fixed: moved up 0.5 (bbox +0.5 low)
shirt - verified
paw-print - verified
dumbbell - verified
ball - verified
dice - verified (near-sym-tb 2.1 is antialiasing; pips exactly symmetric)
graduation-cap - verified
carrot - fixed: ridge strokes poked 0.5-0.9 outside the body edge; they now start exactly on the edge, alternate sides 3.5 apart; centred (bbox was -0.55 / +0.55)
fish - verified (body exactly symmetric; near-sym-tb = eye)

## Cross-module notes (not edited)
- b_interface `history`: clock hands pl(12,7.5,12,12,15,14) (hour hand 34 deg) differ slightly from clock/alarm-clock (30 deg, 3.5 x 2).
- h_commerce `truck` uses round side-view wheels; car/bus use front-view tyre stubs (different views, so expected).

## dev

# Round 3 log: k_dev (Development, 51 icons)

Audit before: /tmp/rv3_dev/audit0.txt, after: /tmp/rv3_dev/audit2.txt. `review.py ... k_dev`: 0 "!!" lines.
Reference icons were re-read at the end; three changed under me during the round (g_tech `bug` lower
leg, g_tech `database` band 12 -> 11.75, f_files `book` body/pages, i_places `globe` knock-outs) and
the dependants here were matched to the newest versions.

terminal-square - fixed: prompt now matches `terminal` (underscore on the chevron baseline y15, gap 2.5); marks re-centred (7..17)
code-xml - verified: chevrons 4.5x9 (smaller than `code` to make room for the slash), slash 4 clear of the tips, centred
brackets - fixed: rebuilt as an exact arc path (was rpoly); height 3.5..20.5 = `braces`. near-sym-tb 1.5% is raster bias (geometry exactly mirrored about y12; `braces` itself shows 2.7%)
parentheses - fixed: height 3..21 -> 3.5..20.5 to match `braces`/`brackets`; curve rhythm now the same as `variable` (45-degree entry, flat mid); "light" = thin glyph, fine
variable - verified: same curve as parentheses, x 6x7 centred, >=2.5 clear of the curves
function - verified: square keyline, f centred in the tile
regex - fixed: asterisk moved to (15.75,8.75) and dot to y15.25 so the bbox is centred (was -0.15/-0.2); mass-drift is the intended diagonal composition
square-slash - verified
search-code - verified: lens/handle = a_core `search`; chevrons 3.5 clear of the rim
replace - verified: 180-degree rotationally symmetric
diff - fixed: was 0.7 off-centre (too high) and small; plus 11x11 + minus 11 wide, 6 gap, bbox centred
equal-not - verified: bars 14 wide like plus/minus, 6 apart, slash centred
option - verified: glyph 3..21 x 6..18 centred; mass-drift/light are inherent to the glyph shape
infinity - verified: exact mirror, full width
git-fork - verified: nodes r3 at the git grid (6/18, 5.5/18.5); mass-drift up is the two top nodes (intended)
git-compare - verified: = `git-pull-request` path + head size 3, 180-degree symmetric
git-pull-request-closed - verified: nodes/lines = `git-pull-request`; x is the b_x badge size (5)
git-graph - verified: connectors start/end exactly on node edges; mass-drift left = two nodes on the left (like `git-merge`)
git-branch-plus - verified: plus = b_plus badge at (18,18), 3 clear of the branch end
server-cog - fixed: bottom-rack mark lengthened to 6.5..10 (= `server`); offgrid = cog teeth angles
server-off - verified: racks = `server`, marks moved off the slash, slash/gap like `wifi-off`/`cloud-off`; "heavy" = family weight
database-backup - fixed (family sync): trimmed database now follows `database` band at y11.75 (was 12); clock 3+ clear
database-search - fixed (family sync): same db_trim update; lens/handle gap ratio = `search`
database-zap - fixed (family sync): same db_trim update; bolt 45-degree legs like `battery-charging`
cloud-cog - fixed: was 0.8 off-centre (cog hangs below the cloud); cloud_el raised 1.25 (as weather clouds do), trim recomputed to stay 3 clear of the cog teeth; mass-drift = cog badge (intended)
container - verified: 20x14 landscape, ribs 3.5 apart and centred; near-sym-tb 1.1% is raster bias (geometry symmetric)
boxes - fixed: bottom cubes touched each other and the top cube overlapped them; redrawn as honeycomb (R4.75, neighbouring parallel edges exactly 3 apart); edges drawn like `box` (outline Y to the corners, filled Y knock-outs stop short); mass-drift = pyramid (intended)
network - fixed: nodes r2.5 -> r2.75 (= `share-nodes`), spokes now start exactly on the hub edge, hub lowered to 14 so the bbox is centred (was -0.3); mass-drift down is inherent to a 3-fold figure, bbox-centred like `alert-triangle`
workflow - verified: squares = layout tiles (7.5, r2), connector r2.5
memory-stick - fixed: chips were 2.5 apart (< 3 rule, clogged at w2); now 2.5 wide, 3 apart, 3.25 from the body sides; "heavy" = dense object
cable - verified: 180-degree symmetric, cable runs 6 apart
ethernet-port - verified: centred 4..20, pins 3 apart and centred; mass-drift up = pins at the top (real RJ45)
globe-lock - fixed: matched updated `globe` (filled knock-outs now end inside the body); right lens and left lens trimmed and circle arc trimmed (100..355) so everything is >= 3 from the lock (right lens was 1.6 from the shackle)
bug-off - fixed (family sync): rebuilt on the redrawn `bug` (head dome, flat-top body, new legs); leg lying along the slash dropped
bug-play - fixed (family sync): new `bug` at 3/4 size with grid-aligned offsets; play badge enlarged to 7x8 and bbox centred (was -0.85/-0.5)
flask-conical - verified: bbox -0.25 y kept (heavy base sits slightly high optically); liquid level knock divides the fill
test-tube - fixed: was +1.0 off-centre and at 40 degrees; now 45 degrees (= wrench/hammer) and slid along its own axis to centre
file-json - verified: braces span the doc mark area 8..16, centred at y14.5, gap 3 = `file-code`
file-terminal - fixed: chevron now = `file-code` arm (2.5x5 from x8), underscore 13..16; marks centred (was 12.125)
file-diff - fixed: marks re-centred on the doc mark centre y14.5 (were centred at 14)
folder-git - verified: same mark as `repository`; offgrid = shared FOLDER tab path
folder-code - fixed: chevron gap 3.5 -> 3 (= `file-code`); offgrid = shared FOLDER tab path
repository - fixed (family sync): book body/pages now = updated f_files `book` (r1.5 right corners, page block r1.5); near-sym-lr = spine (intended)
book-code - fixed: same book update; chevron gap 4 -> 3 (= `file-code`)
list-tree - verified: rows 7 apart, centred, branch 3 clear of the item lines
folder-tree - fixed: top folder narrowed to 7.5 so it is >= 3 clear of the middle folder (was 2, touching at w2) and centred over the stem
logs - verified: 4 rows 5 apart, centred; mass drift = ragged line ends
wrench - fixed: was +0.5 off-centre; slid along its 45-degree axis; handle 3.5 -> 3 to match hammer
hammer - fixed: was +0.9 off-centre; slid along its 45-degree axis (now +0.15)
construction - verified: posts/stripes symmetric, stripes ~4.8 apart, bbox centred
atom - verified: 3 ellipses rx10 at 0/60/120, exact symmetry; "heavy" = three orbits

## design

# Round 3 log: l_design (54 icons), geometry and proportion pass

Families were checked side by side with family.py against the newest references: b_interface layout-*,
layout-grid, layout-dashboard (now 7.25 cells / 3.5 gap), toggle-left, sliders; f_files align-*,
type/heading/bold (cap 4.5..19.5), pen-tool/brush/ruler; i_places sun (r4.5, ray gap 3, length 2.25).
Shared constants in the module: DASH_GAP 3.25 for every dashed icon. Small double arrows use a head leg of 3,
45 deg (the small in-icon head that g_tech/k_dev/e_media use).

app-window - fixed: body was 20x17 landscape (off keyline); now the 18 square (SQ) with its divider at y9 like panel-top, dots centred in the header (y6, x 6.5/10, 3.5 apart so they stay apart at width 2)
panel-top - verified (divider y9 = layout-sidebar x9)
panel-bottom - verified (divider y15, mirror of panel-top)
panel-right - verified (divider x15; near-sym-tb 2.3% is a raster rounding artefact, geometry exact)
layout-template - fixed: header 6.5 tall and square 8 did not match any grid; now the layout-grid module (cells 7.25, gap 3.5), lines start x13.75, 3.25 apart
layout-list - fixed: cells 7.5/gap 3 -> 7.25/gap 3.5 (layout-grid); line pairs 3.25 apart, exactly centred on each cell, start x13.75 (mass drift left = thumbnails, intentional; tb asymmetry = long/short line order, intentional)
align-objects-top - verified (master: bars 5 wide, 4 apart, r1.5, 3.5 below the edge line; mass drift intentional)
align-objects-bottom - verified (exact flipy of top)
align-objects-middle - fixed: bars were 5 apart at 4.5/14.5; now the same bars as top (5..10, 14..19), line breaks moved to match
align-objects-center - fixed: follows middle (exact rot90)
distribute-horizontal - fixed: box 7 wide r2 -> 5 wide r1.5, same bar as the align icons
distribute-vertical - fixed: follows (exact rot90)
component - verified (4 diamonds, symmetric, 2..22)
blocks - fixed: cells -> 7.25/gap 3.5 (layout-grid); diamond was 0.25 off its cell centre (up-right), now centred, tips overshoot the cell by 0.2 (optical)
bezier-curve - fixed: was 0.75 low; now centred. Anchor 5x5 -> 4x4 r1 (= vector-square nodes), handle ends r1.75 -> r2, curve feet now under the handle centres (x4/x20) (mass high = handles, intentional)
lasso - verified (loop up-left by nature; bbox centre +0.25)
vector-square - verified (nodes 4x4 r1; near-sym 1.2% raster artefact)
pencil-ruler - verified (45 deg like pen/brush/ruler family)
drafting-compass - fixed: whole drawing moved down 0.25 (bbox centre -0.4 -> -0.1)
square-dashed - fixed: side dashes 4.5 vs bent corner pieces 5.7 and unequal; new routine gives 8 equal dashes (one per corner, one per side) of 5.11 with equal 3.25 gaps (near-sym-tb is raster only)
circle-dashed - fixed: 10 dashes of 3.03 -> 8 dashes of 4.60, gap 3.25; closest whole count to the square's 5.11 on the r10 keyline (near-sym-lr 4.9% is a raster crop artefact, the 8 arcs are exactly symmetric)
group - fixed: same dashed frame as square-dashed; inner square+circle centred (6..18, was 6.5..18); frame listed after them so the circle's filled-style gap no longer clips a dash at width 2
ungroup - fixed: squares 9 -> 9.5 so the corner dashes equal the square's (5.18) with the shared 3.25 gap (was gap 2.5); squares at (2,2)/(12.5,12.5), inner corners 3.5 apart
flip-horizontal - fixed: axis now 4 dashes with the shared 3.25 gap (was 5 dashes, gap 3); triangles verified (bottom-heavy mass is the shape)
flip-vertical - fixed: follows (exact rot90 of flip-horizontal)
resize - verified (diagonal head axis legs 4.25 balanced to its short shaft; 3.5+ clear of frame and box)
dimensions - fixed: bbox was -0.35 off; box 8.5..21.5, arrows at 4.5 (centred -0.05); heads 2.5 -> 3
blend - verified (two r6.5 circles use the full 20 width; lens solid, filled knock-out arcs even)
contrast - verified (r10 keyline, half-disc r6.5 = 3.5 gap; heavy and mass drift intentional)
sun-moon - fixed: disc r5 / rays 8..10 -> sun's exact disc r4.5, ray gap 3, length 2.25; moved +1 in x so the solid dark half balances the one-sided rays (mass +0.26). bbox -1.6 is intentional: rays exist on the left half only
swatch-book - verified (fan pivot dot, bands knock out evenly; mass drift = fan)
paint-roller - fixed: was off (-0.25, +0.3) and grip ran to 21.5; roller 14.5 wide, handle at x21, grip 14..21, now centred
spray-can - fixed: was 1.15 low and 0.35 right; can raised 1 (cap 4.5..8.5, body 8.5..21), body 10.5 wide with cap centred on it, label band 5 below the shoulder, spray dots re-spaced 3 from the nozzle; centred (mass left = can, intentional)
case-sensitive - fixed: was 0.6 left; shifted to centre; 'a' x-height 6.5 -> 7 (0.47 of the 15 cap); cap/baseline 4.5..19.5 = type/heading/bold
letter-spacing - fixed: was 0.5 low; raised 0.5 (A 2.5..13, guides 16.5..21.5, arrow y19); heads 3. A cap is 10.5 (composite: the measure needs the bottom third)
line-height - fixed: was 0.5 left; guides 3..8, arrow on x5.5, heads 3 (tb asymmetry = short last line, intentional)
line-weight - fixed: ink gaps were unequal (3.75 / 3.25) and 0.55 low; bands at 4.5 / 9.5 h1.5 / 16 h3.5 give equal gaps at every width and centre exactly (heavy by nature)
text-input - fixed: field 11 -> 12 tall (toggle is 13, field read small beside it); caret 9..15 keeps 3 padding
dropdown - fixed: same field; content padding was 4 left / 3 right, now 4 / 4 (text 6..11, chevron 14..18)
accordion - verified (rows 4 apart, chevrons centred on their lines)
tabs - fixed: tab bar y8 -> y9 to match the panel-top / app-window divider
modal - fixed: body was 20x17 landscape; now the SQ keyline; inner dialog 11x8 centred (3.5 side padding), line 9.5..14.5 identical in both styles
carousel - verified (brackets centred on the card, indicator gaps equal 3.5)
progress - verified (pill 20x8, 3 padding left and vertical, 50% fill both styles)
sitemap - verified (child boxes 3.25 apart, centred under the bar ends)
breakpoints - fixed: heads 2.25 -> 3 (shared small head); pyramid mass intentional
spacing-horizontal - fixed: bars 3 -> 3.5 wide (outline slot at width 2 was a 1-unit sliver, now 1.5); arrow 8.5..15.5, heads 2 -> 3
spacing-vertical - fixed: follows (exact rot90)
radius - verified (light: a single corner stroke by design; symmetric about the diagonal)
union - verified (BA/BB shared constants: 12.5 squares r2.5 at 3 and 8.5)
subtract - verified (same BA/BB; heavy = solid result, intentional)
intersect - verified (same BA/BB)
exclude - verified (same BA/BB; heavy = solid result, intentional)
diamond - verified (full 20, r2.5)

Final checks: review.py l_design prints no "!!" lines. audit flags left are explained above: mass-drift/heavy/light
by the object's nature; near-sym on exactly symmetric geometry (panel-right, align-objects-middle, vector-square,
square-dashed, circle-dashed, flip-vertical, text-input, modal, progress, spacing-vertical) are raster crop
artefacts; app-window / dropdown / layout-list / line-height asymmetries are intentional; sun-moon off-centre explained.
