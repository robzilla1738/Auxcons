DONE = "home search heart star bell user users settings menu x check plus minus info help-circle alert-triangle check-circle x-circle arrow-right chevron-right refresh-cw download".split()
G = {}
G["b_interface"] = ("Interface", """plus-circle minus-circle alert-circle alert-octagon check-square x-square plus-square minus-square
square circle triangle hexagon more-horizontal more-vertical grid layout-grid list list-checks list-ordered
layout-sidebar layout-dashboard layout-columns layout-rows filter sliders-horizontal sliders-vertical toggle-left toggle-right
eye eye-off zoom-in zoom-out maximize minimize external-link link unlink log-in log-out power trash pencil copy
clipboard clipboard-check bookmark bookmark-check flag tag pin share share-nodes upload refresh-ccw rotate-cw rotate-ccw
undo redo loader history bell-off bell-ring star-half thumbs-up thumbs-down smile frown sparkles zap award trophy
crown gift rocket target lightbulb puzzle command circle-dot""")
G["c_arrows"] = ("Arrows", """arrow-left arrow-up arrow-down arrow-up-right arrow-up-left arrow-down-right arrow-down-left
chevron-left chevron-up chevron-down chevrons-left chevrons-right chevrons-up chevrons-down chevrons-up-down
chevron-first chevron-last caret-up caret-down caret-left caret-right arrow-left-right arrow-up-down arrows-swap
arrow-circle-right arrow-circle-left arrow-circle-up arrow-circle-down corner-up-left corner-up-right
corner-down-left corner-down-right move shuffle repeat repeat-once arrow-big-up arrow-big-down
arrow-up-to-line arrow-down-to-line arrow-left-to-line arrow-right-to-line trending-up trending-down
navigation navigation-north compass locate crosshair merge split sort-asc sort-desc""")
G["d_comms"] = ("Communication", """mail mail-open mails inbox send paperclip message-circle message-square messages
message-dots message-plus phone phone-call phone-incoming phone-outgoing phone-missed phone-off voicemail megaphone
rss broadcast reply reply-all forward contact-book at-sign hash quote languages
user-plus user-minus user-check user-x user-circle user-square user-group id-badge baby hand-wave handshake
heart-handshake party-popper mail-check mail-plus user-search""")
G["e_media"] = ("Media", """play pause stop play-circle pause-circle stop-circle skip-forward skip-back fast-forward rewind
volume volume-low volume-high volume-x mic mic-off headphones speaker music music-note disc radio podcast
film clapperboard tv camera camera-off image images aperture focus video video-off cast airplay subtitles
audio-lines waveform list-music record screen-share live image-plus headset camera-flip""")
G["f_files"] = ("Files & Editing", """file file-text file-plus file-minus file-check file-x file-search file-code file-image
file-audio file-video file-archive file-spreadsheet files folder folder-open folder-plus folder-minus folder-check folders
archive save notebook book book-open library newspaper sticky-note
bold italic underline strikethrough type heading align-left align-center align-right align-justify indent outdent pilcrow
highlighter eraser pen-tool brush paint-bucket palette pipette ruler scissors crop scan wand layers frame shapes
superscript subscript text-cursor file-lock file-down clipboard-list signature""")
G["g_tech"] = ("Devices & Data", """monitor laptop smartphone tablet smartwatch keyboard mouse printer server database hard-drive
cpu usb battery battery-low battery-charging battery-full plug wifi wifi-off bluetooth signal antenna router gamepad
cloud cloud-upload cloud-download cloud-off terminal code braces git-branch git-commit git-merge git-pull-request bug
qr-code barcode webhook binary
bar-chart bar-chart-horizontal line-chart pie-chart area-chart activity gauge table candlestick scatter-chart presentation
kanban funnel monitor-smartphone sd-card mouse-pointer cursor-click satellite bot""")
G["h_commerce"] = ("Commerce & Security", """shopping-cart shopping-bag store credit-card wallet banknote coins receipt dollar-sign
euro pound yen bitcoin piggy-bank calculator ticket badge-percent truck package package-check box landmark briefcase
hand-coins gem safe scale
lock unlock key shield shield-check shield-alert shield-off fingerprint scan-face lock-keyhole password badge-check
id-card siren ban key-round shopping-basket percent tags shield-user""")
G["i_places"] = ("Weather, Places & Time", """sun moon cloud-rain cloud-snow cloud-lightning cloud-sun cloud-moon cloud-drizzle cloud-fog
wind snowflake thermometer droplet umbrella rainbow sunrise sunset leaf tree flower sprout mountain waves flame
map map-pin globe route signpost building building-2 car bus train plane bike ship anchor fuel parking luggage tent
clock alarm-clock timer hourglass calendar calendar-check calendar-plus calendar-x calendar-days map-pin-plus cloud-hail moon-star""")
G["j_life"] = ("Life & Objects", """bed bath sofa lamp door coffee utensils pizza apple wine cake ice-cream cookie
heart-pulse stethoscope pill syringe hospital bandage brain dna accessibility glasses shirt paw-print dumbbell
ball dice graduation-cap carrot fish""")
if __name__ == "__main__":
    allv = list(DONE); tot = len(DONE)
    for k, (cat, s) in G.items():
        names = s.split(); print(k, cat, len(names)); tot += len(names); allv += names
    import collections
    print("total", tot, "dups", [n for n, c in collections.Counter(allv).items() if c > 1])
