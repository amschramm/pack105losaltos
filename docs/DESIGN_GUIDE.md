# Pack 105 — design and art guide

Approved direction: December 1, 2026. Oak Avenue Elementary, Los Altos. This is the shared source of design guidance for humans and agents.

## Palette

| Role | Hex | Use |
| --- | --- | --- |
| Oak blue | #00788D | Primary brand, hero, primary buttons |
| Golden yellow | #FFC72C | Join buttons and selective highlights, with dark ink text |
| Deep blue | #026473 | Hover states, links, focus outlines |
| Warm white | #F7F8F5 | Main page background |
| White | #FFFFFF | Cards, text on primary blue |
| Pale blue | #EAF4F6 | Soft sections and supporting surfaces |
| Dark ink | #20343B | Text on light surfaces and yellow |
| Soft border | #CEDDDF | Decorative separators |
| Muted text | #53666D | Secondary text on light backgrounds |

Blue, yellow and deep blue were extracted from Oak's website styles on December 1, 2026, not from a verified official brand standard. Sources: https://www.oakschool.org/ and https://files.smartsites.parentsquare.com/9662/css14768.css . Other shades are Pack 105 design choices.

Use roughly 70% light neutrals, 25% blue and 5% yellow across the interface. Artwork can use natural greens, wood tones and sky colors. White on primary blue and dark ink on yellow are the standard text pairings. Do not use white text on yellow or small yellow text on blue. Check contrast when changing pairings. Keep inline links distinguishable without relying only on color.

## Selected illustration direction

The user selected option 3, **Chunky Saturday-morning mystery**, from five Garbage Game style explorations. For this family website, translate it into welcoming Saturday-morning adventure cartoons: crisp chunky shapes, strong silhouettes, controlled outlines, restrained cel shading, dimensional scenery and warm adventurous light. The Pinewood Derby illustration below is the visual reference.

Use original, polished illustrations with recognizable subjects and enough detail to feel crafted. Keep a consistent level of detail across cards. Avoid primitive geometric SVG clipart, photorealism, anime, heavy painterly texture, paper cutouts and rubber-hose distortion; those were other explored directions, not the chosen style. Functional UI icons may still use simple SVGs.

Use Oak blue and yellow for meaningful accents such as cars, tents, equipment and clothing. Natural scenery does not need to become blue and yellow. Illustrations are conceptual; do not present them as photographs of actual Pack events or precise depictions of named venues.

## Composition and subject rules

- Pinewood Derby: small homemade wooden wedge car, black wheels, number 105, no driver or windshield. **Car races toward the finish.** Finish stripe and banner must lie ahead of its nose; motion lines trail behind. Preserve both car and finish in card rendering.
- Kayaking: friendly child/adult participation, calm water, correctly worn life jackets.
- Observatory: domed observatory and visible telescope, inviting twilight or stars; generic illustration rather than an architectural claim about Chabot.
- Growing together: young oak tree, cooperative planting, recognizable hands and tools.
- Hero: tent, river, woodland and mountains; focal tent must survive responsive cropping.
- No embedded headings or button labels in artwork. Add website text as HTML. Review proportions, anatomy, equipment and action direction before use.

## Asset inventory

Activity assets are generated illustrations exported to WebP, 1672 × 941. The Kristi portrait is 640 × 640. The originals were generated in this conversation; the optimized committed WebP files are the repository's portable visual references.

| File in dist/assets | Placement |
| --- | --- |
| campsite.webp | Hero illustration |
| kayaking.webp | Get out on the water |
| pinewood-derby.webp | Make something yours; approved style anchor |
| observatory.webp | Stay curious |
| planting.webp | Grow together |
| kristi-schramm.webp | Cubmaster portrait on leadership page; stylized from user-provided photo |

![Approved Pinewood Derby direction](../dist/assets/pinewood-derby.webp)

Cards show the entire image at its native aspect ratio (object-fit: contain). Do not crop the finish line away. Hero uses object-fit: cover and a 45% horizontal focal point; inspect narrow screens after changing its layout. Keep width/height attributes, descriptive alt text, lazy loading on below-the-fold cards and high fetch priority only on the hero. Aim below 500 KB per web image while maintaining illustration quality.

## Reusable artwork brief

“Create a polished original Saturday-morning adventure cartoon illustration of [subject]. Crisp chunky shapes, strong silhouettes, controlled outlines, restrained cel shading, natural woodland scenery, warm adventurous light. Oak teal blue #00788D and golden yellow #FFC72C accents. Landscape 16:9 composition with the important subject and action safely in frame. No embedded text except approved car number 105. Match the committed Pinewood Derby reference. [Add subject-specific composition rules above.]”

## Typography and implementation

Keep DM Sans for interface/body and Fraunces for expressive headings. Keep the existing responsive structure; color and artwork refreshes do not authorize rewriting factual content, fees or links. Source: dist/app.js and dist/style.css. No build step is required. Test JavaScript syntax, check all image paths, inspect card compositions and hero crop, and exercise navigation before publishing. Preserve existing Site access permissions.

Leader portraits should preserve each person’s recognizable features, glasses and expression, using controlled outlines and warm cel shading. Kristi’s portrait uses her teal shirt and yellow flower against a pale blue oak-leaf background. Keep the whole square portrait visible and provide descriptive alt text.
