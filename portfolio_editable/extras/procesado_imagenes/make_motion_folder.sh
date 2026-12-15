#!/bin/bash
set -e
S=/tmp/claude-0/s/639201438675/scratchpad
R=/home/user/Claude-code-
D=$S/pkg/Andrea_Bonilla_Motion_2026
rm -rf "$D"; mkdir -p "$D/M06_Siman_Regreso_a_Clases_HTML5_banners"
enc() { # re-encode for delivery: same size and frame rate, H.264 high quality, audio kept
  ffmpeg -v error -y -i "$1" -map 0:v:0 -map 0:a:0? -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"; }
cpy() { ffmpeg -v error -y -i "$1" -map 0 -c copy -movflags +faststart "$2"; }
enc "$S/in_ecom/montaje-siman-ecommerce.mp4"            "$D/M01_Siman_Ecommerce_film_16x9.mp4"
enc "$S/in_ecom/bombazos/lavadora bombazo.mp4"           "$D/M02_Siman_Bombazos_Dryer_1x1.mp4"
enc "$S/in_ecom/bombazos/pantalla bombazo.mp4"           "$D/M03_Siman_Bombazos_TV_1x1.mp4"
enc "$S/in_ecom/bombazos/refri bombazo.mp4"              "$D/M04_Siman_Bombazos_Fridge_1x1.mp4"
enc "$S/bts/in/montaje-banners-mockup.mp4"               "$D/M05_Siman_Regreso_a_Clases_Mockup_film_16x9.mp4"
for b in 120x600 300x50 320x50 336x280 468x60 728x90; do cpy "$S/bts/out/b_$b.mp4" "$D/M06_Siman_Regreso_a_Clases_HTML5_banners/Banner_$b.mp4"; done
enc "$S/mails/in/montaje-mails-recibidos.mp4"            "$D/M07_Siman_Email_Inbox_film_16x9.mp4"
enc "$S/in_kiss-day/kiss-day-historia.mp4"               "$D/M08_Siman_Kiss_Day_Story_9x16.mp4"
enc "$S/in_honor/honor-x-series-post.mp4"                "$D/M09_Siman_HONOR_X_Series_Post_1x1.mp4"
enc "$R/LOccitane_Motion/LOccitane_horizontal_16x9.mp4"  "$D/M10_LOccitane_Route_Horizontal_16x9.mp4"
cpy "$R/LOccitane_Motion/LOccitane_story_01_tuscania_9x16.mp4"       "$D/M11_LOccitane_Story_Tuscania_9x16.mp4"
cpy "$R/LOccitane_Motion/LOccitane_story_02_sigue_la_ruta_9x16.mp4"  "$D/M12_LOccitane_Story_Follow_the_route_9x16.mp4"
cpy "$R/LOccitane_Motion/LOccitane_story_03_santa_elena_9x16.mp4"    "$D/M13_LOccitane_Story_Santa_Elena_9x16.mp4"
enc "$S/motion/in/loc_motion.mp4"                        "$D/M14_LOccitane_Full_story_9x16.mp4"
enc "$R/LOccitane_Motion/LOccitane_feed_4x5.mp4"         "$D/M15_LOccitane_Feed_4x5.mp4"
enc "$R/LOccitane_Motion/LOccitane_feed_1x1.mp4"         "$D/M16_LOccitane_Feed_1x1.mp4"
cpy "$S/motion_page/sz_recap.mp4"                        "$D/M17_LOccitane_Switzerland_2022_Year_in_review_16x9.mp4"
cpy "$S/motion_page/sz_week.mp4"                         "$D/M18_LOccitane_Switzerland_A_week_to_remember_16x9.mp4"
cpy "$R/Sesderma_8M/Sesderma_8M_story_promo_GT_9x16.mp4" "$D/M19_Sesderma_8M_Promo_story_GT_9x16.mp4"
cpy "$R/Sesderma_8M/Sesderma_8M_feed_promo_GT_4x5.mp4"   "$D/M20_Sesderma_8M_Promo_feed_4x5.mp4"
cpy "$R/Sesderma_8M/Sesderma_8M_post_saludo_1x1.mp4"     "$D/M21_Sesderma_8M_Greeting_1x1.mp4"
enc "$S/out_3d/Lipstick_motion_study.mp4"                "$D/M22_Lipstick_3D_motion_study_16x9.mp4"
cd "$S/pkg" && rm -f Andrea_Bonilla_Motion_2026.zip && zip -q -r -0 Andrea_Bonilla_Motion_2026.zip Andrea_Bonilla_Motion_2026
du -sh "$D" "$S/pkg/Andrea_Bonilla_Motion_2026.zip"
echo DONE
