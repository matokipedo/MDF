# SOP media (mock placeholders)

Every crop has a 6-step SOP in `content.js` (`sop`). Each step has one photo and one short video here,
named `<crop>-<step>.jpg` and `<crop>-<step>.mp4`. Right now they are **mock-ups**: drawn by `tools/sop-mock-media.py`
(free, open-source Python + Pillow + FFmpeg) and labelled MOCK on the image, so nobody mistakes them for field evidence.

## Swap a mock for the real thing (like changing a record in the same crate slot)

1. Shoot the photo or video listed in the table below (local farmers, local plot, one practice per clip).
2. Shrink it for low-bandwidth phones: photo 960 px wide JPEG, under 150 KB; video 480p, under 60 s, under 3 MB.
   Free one-liners: `ffmpeg -i in.jpg -vf scale=960:-2 -q:v 5 maize-2.jpg` and
   `ffmpeg -i in.mov -vf scale=-2:480 -c:v libx264 -profile:v baseline -crf 30 -preset slow -c:a aac -b:a 48k -movflags +faststart maize-2.mp4`.
3. Put it here with **exactly the same name**, replacing the mock.
4. In `content.js`, set `mock:false` on that step once both its photo and video are real. The MOCK badge and shot note disappear.

| File | Crop | Step | What the real photo and video should show | Status |
|---|---|---|---|---|
| maize-1 | maize | 1. Clear and mark the land | Lead farmer marking straight rows with a string on cleared land. | mock |
| maize-2 | maize | 2. Plant on moist soil | Hands placing seed and a fertiliser cap beside it in a moist row. | mock |
| maize-3 | maize | 3. Fill gaps, weed and top-dress | Farmer weeding between rows and covering urea with soil. | mock |
| maize-4 | maize | 4. Scout for fall armyworm | Close-up of armyworm damage in the funnel and a farmer counting plants. | mock |
| maize-5 | maize | 5. Harvest at maturity | Thumbnail pointing at the black layer on a maize grain. | mock |
| maize-6 | maize | 6. Dry well and store sealed | Salt test in a clear bottle, then sealed bags on a pallet. | mock |
| sesame-1 | sesame | 1. Make a fine, level seedbed | Raked, crumbly seedbed on a gentle slope with no puddles. | mock |
| sesame-2 | sesame | 2. Sow thin and shallow | Mixing seed with sand in a bowl, then dribbling it into a shallow row. | mock |
| sesame-3 | sesame | 3. Thin and weed early | Hand thinning seedlings, with a measuring stick on the row. | mock |
| sesame-4 | sesame | 4. Check leaves and pods | Close-up of webworm on a sesame tip and a hand removing it. | mock |
| sesame-5 | sesame | 5. Cut before pods split | Sickle cutting sesame stems and tying a small bundle. | mock |
| sesame-6 | sesame | 6. Dry upright, shake out, store clean | Bundles standing on a tarpaulin, then tapping seed out. | mock |
| pigeonpea-1 | pigeonpea | 1. Plan rows with the maize | Field marked with maize and pigeon pea rows side by side. | mock |
| pigeonpea-2 | pigeonpea | 2. Plant with the first rains | Farmer dropping 2 to 3 seeds into a hole between maize rows. | mock |
| pigeonpea-3 | pigeonpea | 3. Thin, weed, let it grow on | Young pigeon pea plants between maize, being weeded. | mock |
| pigeonpea-4 | pigeonpea | 4. Watch pods at flowering | Shaking a pigeon pea plant over a light cloth, pests visible. | mock |
| pigeonpea-5 | pigeonpea | 5. Pick dry pods in rounds | Hands picking brown pods and leaving green ones. | mock |
| pigeonpea-6 | pigeonpea | 6. Thresh and protect from weevils | Beating a bag of pods, then sealing a hermetic bag. | mock |
| groundnut-1 | groundnut | 1. Loosen light soil | Hand pressing into loose sandy soil on a prepared field. | mock |
| groundnut-2 | groundnut | 2. Plant whole seed early | Sorting good and bad seed on a tray, then planting a row. | mock |
| groundnut-3 | groundnut | 3. Weed early, then leave the soil alone | Pegs entering the soil under a groundnut plant. | mock |
| groundnut-4 | groundnut | 4. Stop rosette and leaf spot | A rosette plant next to a healthy one, then being pulled out. | mock |
| groundnut-5 | groundnut | 5. Test-lift, then harvest | Opening a pod to show the dark inner shell and a full kernel. | mock |
| groundnut-6 | groundnut | 6. Dry fast, sort, store dry | Ring-shaped drying stack, then hand-sorting nuts on a tarpaulin. | mock |
| tomato-1 | tomato | 1. Raise strong seedlings | Nursery bed with grass shade and seedlings in lines. | mock |
| tomato-2 | tomato | 2. Transplant in the cool of the day | Lifting a seedling with soil and planting it in a watered hole. | mock |
| tomato-3 | tomato | 3. Stake, mulch, water at the base | Tying a tomato to a stake, mulch on the ground. | mock |
| tomato-4 | tomato | 4. Find Tuta and blight early | Close-up of Tuta mines on a leaf and blight patches. | mock |
| tomato-5 | tomato | 5. Pick at first colour | Hands picking a tomato at first colour into a crate. | mock |
| tomato-6 | tomato | 6. Sort in shade, pack in crates | Sorting tomatoes into crates under a tree. | mock |
| cabbage-1 | cabbage | 1. Raise seedlings in a nursery | Cabbage nursery bed under grass shade. | mock |
| cabbage-2 | cabbage | 2. Transplant at 4 to 5 leaves | Planting cabbage seedlings in holes with manure. | mock |
| cabbage-3 | cabbage | 3. Water steadily and feed | Watering at the base of cabbage plants with mulch. | mock |
| cabbage-4 | cabbage | 4. Look under the leaves | Turning a cabbage leaf to show caterpillars underneath. | mock |
| cabbage-5 | cabbage | 5. Cut firm heads | Pressing a cabbage head, then cutting it with wrapper leaves. | mock |
| cabbage-6 | cabbage | 6. Keep cool and sell fast | Cabbage heads in one layer under shade ready for market. | mock |
| onion-1 | onion | 1. Grow pencil-thick seedlings | Onion seedlings next to a pencil for size. | mock |
| onion-2 | onion | 2. Transplant shallow and close | Trimming seedlings and planting them in close rows. | mock |
| onion-3 | onion | 3. Weed by hand often | Hand weeding between close onion rows. | mock |
| onion-4 | onion | 4. Check for thrips and leaf blotch | Close-up of thrips damage on onion leaves. | mock |
| onion-5 | onion | 5. Harvest when tops fall | Field of onions with fallen tops, bulbs being pulled. | mock |
| onion-6 | onion | 6. Cure in shade, store airy | Onions curing under a shade roof, then in net bags. | mock |
| leafy-1 | leafy | 1. Make rich beds near water | Raised beds with manure dug in, a watering can nearby. | mock |
| leafy-2 | leafy | 2. Sow or transplant couve | Transplanting couve seedlings into a bed. | mock |
| leafy-3 | leafy | 3. Water, mulch, feed | Watering a mulched bed of couve. | mock |
| leafy-4 | leafy | 4. Remove aphids and caterpillars | Hand picking caterpillars off couve leaves. | mock |
| leafy-5 | leafy | 5. Pick lower leaves often | Snapping off lower couve leaves, leaving the top. | mock |
| leafy-6 | leafy | 6. Keep fresh and sell the same day | Tying fresh couve bundles in the shade. | mock |
