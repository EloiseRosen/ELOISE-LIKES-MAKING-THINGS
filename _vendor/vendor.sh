#!/bin/sh
set -eu
cd "$(dirname "$0")"

dist=node_modules/lightbox2/dist
cp "$dist"/js/lightbox-plus-jquery.min.js "$dist"/js/lightbox-plus-jquery.min.map ../js/
cp "$dist"/images/close.png "$dist"/images/loading.gif "$dist"/images/next.png "$dist"/images/prev.png ../images/zoom-icons/
# The site keeps Lightbox controls separate from gallery images.
sed 's|\.\./images/|../images/zoom-icons/|g' "$dist/css/lightbox.css" > ../css/lightbox.css
