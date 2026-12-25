#!/usr/bin/env bash
set -euo pipefail
mkdir -p vendor
cd vendor
if [ ! -d "humanoit" ]; then git clone "https://github.com/azakhary/humanoit.git" "humanoit"; fi
(cd "humanoit" && git fetch --all --tags && git checkout --detach "933db0b9be735772aaec8ba076e97b060e168213")
if [ ! -d "CharacterCreator" ]; then git clone "https://github.com/kblood/CharacterCreator.git" "CharacterCreator"; fi
(cd "CharacterCreator" && git fetch --all --tags && git checkout --detach "e41b9b4368fe923ea2d83e4e635b898ce233d815")
if [ ! -d "open-anatomy-3d" ]; then git clone "https://github.com/MervinR07/open-anatomy-3d.git" "open-anatomy-3d"; fi
(cd "open-anatomy-3d" && git fetch --all --tags && git checkout --detach "c050aa7b1bc56ceed668199b01ea017341928d7b")
if [ ! -d "makehuman-js" ]; then git clone "https://github.com/makehuman-js/makehuman-js.git" "makehuman-js"; fi
(cd "makehuman-js" && git fetch --all --tags && git checkout --detach "26e99dceb402e97fe75242d0383d4c26d63d76b4")
if [ ! -d "hyperframes" ]; then git clone "https://github.com/heygen-com/hyperframes.git" "hyperframes"; fi
(cd "hyperframes" && git fetch --all --tags && git checkout --detach "3d1ae5b11451c209e8911d5693a745a4f71a93e0")
if [ ! -d "aniface" ]; then git clone "https://github.com/alysachan830/aniface.git" "aniface"; fi
(cd "aniface" && git fetch --all --tags && git checkout --detach "25b6f500f8e5f2f40547ac797471143c42087525")
if [ ! -d "ccapture.js" ]; then git clone "https://github.com/spite/ccapture.js.git" "ccapture.js"; fi
(cd "ccapture.js" && git fetch --all --tags && git checkout --detach "f4e25a7fca6216740f57c58907d8eda8c882a0ba")
if [ ! -d "face-to-blendshape-3d" ]; then git clone "https://github.com/arturwyroslak/face-to-blendshape-3d.git" "face-to-blendshape-3d"; fi
(cd "face-to-blendshape-3d" && git fetch --all --tags && git checkout --detach "48cc0ea8de6a375e7bd1c574def325fa80fb748a")
if [ ! -d "gsplat-flame-avatar-renderer" ]; then git clone "https://github.com/myned-ai/gsplat-flame-avatar-renderer.git" "gsplat-flame-avatar-renderer"; fi
(cd "gsplat-flame-avatar-renderer" && git fetch --all --tags && git checkout --detach "949ebac1b0df10b4eaa2e7569078584cbfb5522b")
if [ ! -d "metahuman-to-glb" ]; then git clone "https://github.com/smorchj/metahuman-to-glb.git" "metahuman-to-glb"; fi
(cd "metahuman-to-glb" && git fetch --all --tags && git checkout --detach "b08e91a9412ca5640ac02125e5d45050e0fe7559")
if [ ! -d "ossos" ]; then git clone "https://github.com/sketchpunklabs/ossos.git" "ossos"; fi
(cd "ossos" && git fetch --all --tags && git checkout --detach "d1325d878f4875d0eafe42f8861a853263d57081")
if [ ! -d "poseforge" ]; then git clone "https://github.com/wolfgangjblack/poseforge.git" "poseforge"; fi
(cd "poseforge" && git fetch --all --tags && git checkout --detach "4e6606d559f7d191cc8e47101135961de84aa58e")
if [ ! -d "mpfb2" ]; then git clone "https://github.com/makehumancommunity/mpfb2.git" "mpfb2"; fi
(cd "mpfb2" && git fetch --all --tags && git checkout --detach "30c159e4632ce72a6c0c6ec9650987cf432608cc")
if [ ! -d "anny" ]; then git clone "https://github.com/naver/anny.git" "anny"; fi
(cd "anny" && git fetch --all --tags && git checkout --detach "8f35dc2df1c4062fd2fae86734f9705de50c0c2b")
if [ ! -d "THREE-XPBD" ]; then git clone "https://github.com/markeasting/THREE-XPBD.git" "THREE-XPBD"; fi
(cd "THREE-XPBD" && git fetch --all --tags && git checkout --detach "63e757b994cb217d4d41986b0f1ad1b470b9e003")
echo "All 15 pinned repos checked out cleanly."
