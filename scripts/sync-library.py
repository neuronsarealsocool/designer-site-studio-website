"""Refresh public working packs from a Scroll Site Studio installation."""
from pathlib import Path
import argparse,json,zipfile,math,shutil
p=argparse.ArgumentParser();p.add_argument('--skill-root',type=Path,required=True);p.add_argument('--pack',help='Refresh one pack and the combined download');a=p.parse_args()
root=Path(__file__).resolve().parents[1];skill=a.skill_root.resolve()
catalog=json.loads((skill/'catalog.json').read_text(encoding='utf-8'))
examples=json.loads((root/'app/site-examples.json').read_text(encoding='utf-8'))
meta={
'verdant-metrics-studio':('Interactive','An original botanical data studio with a radial illustrative garden, linked sample charts, adjustable goals and a browser-local design brief.',['Data visualization','Vector illustration','Local persistence'],'rebuilt public Site thumbnail',None,None),
'resin-and-relic':('Interactive','An original illustrated natural-history exhibition with a rotating amber resin sculpture, three selectable fictional specimens and a local saved collection.',['Scroll rotation','Canvas illustration','Local persistence'],'rebuilt public Site thumbnail',None,None),
'snowline-portfolio':('Interactive','An illustrated alpine design portfolio with a continuous scroll-driven snowboard, four original project studies and local saved briefs.',['Scroll journey','Vector illustration','Local persistence'],'rebuilt public Site thumbnail',None,None),
'moonlit-menagerie':('Interactive','A nocturnal illustrated toy gallery with five original animal characters, spotlighted niches, story panels and locally saved demonstration bag.',['Toy gallery','Product detail','Local persistence'],'rebuilt public Site thumbnail',None,None),
'lingo-fern-academy':('Interactive','An illustrated language practice landing page with an original animated bird guide, three language choices, phrase reveals and locally saved progress.',['Education','Mascot animation','Local persistence'],'rebuilt public Site thumbnail',None,None),
'halflight-editions':('Interactive','An independent monochrome generative print exhibition with three original procedural vector studies, adjustable density and a locally saved viewing collection.',['Procedural artwork','Print gallery','Local persistence'],'rebuilt public Site thumbnail',None,None),
'wordbloom-atelier':('Interactive','An independent interactive typographic garden with phrase-driven original vector flowers, adjustable petal count, three palettes and browser-local persistence.',['Procedural artwork','Typography','Local persistence'],'rebuilt public Site thumbnail',None,None),
'stillpoint-workspace':('Interactive','An independent silent productivity workspace with procedural ink ribbons, a focus timer, editable intention and browser-local task plan.',['Procedural artwork','Focus timer','Local task plan'],'rebuilt public Site thumbnail',None,None),
'opal-motion-desk':('Interactive','An original fictional motion design portfolio with an illustrated holographic desk, two workspace moods, three selectable project studies and local saved studies.',['Illustrated hero','Mode toggle','Project studies'],'rebuilt public Site thumbnail',None,None),
'aerie-trust-studio':('Interactive','An original fictional resilience studio with a geometric avian sculpture, three illustrative signal-flow scenarios and a locally saved checklist.',['Illustrated hero','Signal flow','Local checklist'],'rebuilt public Site thumbnail',None,None),
'northbank-founder-journal':('Interactive','An original illustrated fictional founder portfolio with a five-milestone timeline, venture category filters and locally saved reading collection.',['Founder portfolio','Interactive timeline','Local collection'],'rebuilt public Site thumbnail',None,None),
'signal-loom-studio':('Interactive','An original silent procedural motion studio with three interference patterns, adjustable intensity and locally saved settings.',['Procedural canvas','Motion','Local preferences'],'rebuilt public Site thumbnail',None,None),
'sundown-coach-routes':('Interactive','An original fictional illustrated scenic coach journey with four selectable chapters, three routes, cabin seat selection and browser-local preferences.',['Scenic journey','Seat selection','Local preferences'],'rebuilt public Site thumbnail',None,None),
'strata-object-lab':('Interactive','An original interactive sectional sculpture exhibit with ceramic shell, copper framework, amber core and locally saved depth and rotation controls.',['Sectional illustration','Material study','Local preferences'],'rebuilt public Site thumbnail',None,None),
'fieldnote-atlas':('Interactive','An original interactive climate-story atlas with schematic regions, illustrated fictional stories and a locally saved reading list.',['Interactive map','Editorial stories','Local preferences'],'rebuilt public Site thumbnail',None,None),
'pebble-desk-pal':('Interactive','An expressive original desktop companion with pointer-following gaze, playful mood buttons and locally saved colourways.',['Interactive character','SVG illustration','Local preferences'],'rebuilt public Site thumbnail',None,None),
'kinetic-kiln':('Interactive','An original interactive ceramic bead sculpture with spring-arranged geometric compositions, simulated gravity, scatter, pause and browser-local preferences.',['Procedural art','Particle physics','Local preferences'],'rebuilt public Site thumbnail',None,None),
'foldline-cycles':('Interactive','An original illustrated folding bicycle showroom with three selectable models, live component customization, folding demonstration and a browser-local demo bag.',['Vector illustration','Product configuration','Local demo bag'],'rebuilt public Site thumbnail',None,None),
'meridian-relay':('Interactive','An original procedural global network observatory with a rotating spherical atlas, selectable sample regional nodes, and browser-local illustrative traffic scenarios.',['Procedural globe','Local scenario','Synthetic metrics'],'rebuilt public Site thumbnail',None,None),
'harborline-cargo':('Interactive','An original illustrated multimodal freight route atlas, with three transport modes, keyboard-controlled journey progress and a browser-local downloadable shipment brief.',['Transport','Route atlas','Local brief'],'rebuilt public Site thumbnail',None,None),
'flowmark-ledger':('Dashboard','An original fictional cashflow workspace with synchronized sample charts, period and activity filters, and locally saved illustrative spending goals.',['Cashflow','Local goals','Sample data'],'rebuilt public Site thumbnail',None,None),
'anvil-continuum':('Portfolio','An original sculptural exhibition with a procedural projected braided metal mesh, orbit controls, three metallic finishes and local material memory.',['Procedural 3D','Metallic materials','Scroll orbit'],'rebuilt public Site thumbnail',None,None),
'rallyfield-tennis-club':('Sports','An original illustrated fictional tennis club with interactive court surfaces, scroll-guided ball motion and a locally saved practice planner.',['Tennis','Interactive courts','Local practice planner'],'rebuilt public Site thumbnail',None,None),
'spritz-signal':('Commerce','An original interactive botanical beverage showcase with a procedurally projected cylindrical can, cursor-responsive ornaments, three flavour worlds and a locally saved demo basket.',['Procedural 3D','Interactive flavours','Local basket'],'rebuilt public Site thumbnail',None,None),
'winter-letterhouse':('Interactive','An original illustrated coastal winter story with four scroll-linked chapters, selectable letters, a controllable lighthouse beacon and local story memory.',['Illustrated fable','Scroll chapters','Interactive beacon'],'rebuilt public Site thumbnail',None,None),
'northmere-field-lodges':('Architecture','An independent illustrated fictional Nordic-inspired lodging journey with three selectable shelters, daytime and nightfall moods, quiet rituals and a local stay planner.',['Illustrated landscape','Day/night mood','Stay planner'],'rebuilt public Site thumbnail',None,None),
'daybreak-roastery':('Ecommerce','An independent fictional coffee roastery with adjustable dawn SVG illustration, editorial origin story, local demo bag, brew calculator, silent timer and delivery preference.',['Adjustable dawn','Demo store','Brew calculator'],'rebuilt public Site thumbnail',None,None),
'clearbrook-service-co':('Interactive','An independent fictional neighbourhood service site with a reactive canvas water illustration, service finder, selectable area map and local demo-request storage.',['Reactive canvas','Service finder','Interactive map'],'rebuilt public Site thumbnail',None,None),
'tide-and-still':('Interactive','An independently built underwater visual study with 10,500 seeded canvas particles morphing between three ocean forms, a quiet timed breathing interval and local scene memory.',['Particle morphing','Scroll navigation','Silent timer'],'rebuilt public Site thumbnail',None,None),
'moss-and-mill':('Interactive','An independent illustrated green-tea ritual with four scroll-linked chapters, interactive grinding, pouring and whisking, selectable ceramics and local ritual saving.',['Illustrated ritual','Scroll navigation','Ceramic selector'],'rebuilt public Site thumbnail',None,None),
'juniper-and-steel':('Interactive','An independent illustrated neighborhood barber studio with three scroll-linked perspective scenes, direct chapter navigation and locally saved example service preferences.',['Illustrated walkthrough','Scroll chapters','Service selector'],'rebuilt public Site thumbnail',None,None),
'cinder-and-crumb':('Interactive','An independent illustrated dessert workshop with four scroll-linked assembly chapters, five original SVG layers, two garnish choices and local recipe saving.',['Scroll assembly','Illustrated layers','Recipe selector'],'rebuilt public Site thumbnail',None,None),
'amberfield-living-archive':('Interactive','An independent botanical-material exhibit with an original illustrated honey specimen, three selectable varieties, motion controls and locally saved selection.',['Material study','Animated vector','Specimen selector'],'rebuilt public Site thumbnail',None,None),
'serein-field':('Commerce','An independent illustrated fictional fragrance gallery with three scent families, six bottle studies, detail notes and a local demo collection.',['Fragrance gallery','Category navigation','Local collection'],'rebuilt public Site thumbnail',None,None),
'copper-noodle':('Commerce','An independent illustrated fictional pasta storefront with scroll-linked sauce chapters, three original cartons and a functional local demo basket.',['Illustrated product','Scroll-linked','Local basket'],'rebuilt public Site thumbnail',None,None),
'bloomfield-morphology':('Interactive','An independent botanical point-cloud exhibit with 2,400 procedural particles that morph between seed, frond and blossom, driven by scrolling or direct controls.',['Particle morph','Scroll-linked','Procedural geometry'],'rebuilt public Site thumbnail',None,None),
'lantern-ledger':('Interactive','An independent illustrated mystery journal with three fictional lost-object puzzles, interactive evidence maps, a movable lens and locally saved case solutions.',['Illustrated journal','Interactive evidence','Local puzzle game'],'rebuilt public Site thumbnail',None,None),
'emberform-lighting':('Commerce','An independent ceramic pendant-light concept with editorial collection, exploded component study, selectable finishes and a locally saved light-level configurator.',['Product study','Exploded view','Light configurator'],'rebuilt public Site thumbnail',None,None),
'fieldmark-harvest':('Workflows','A fictional vineyard operations dashboard with an illustrated field map, synchronized work orders, harvest metrics and locally persisted simulated state.',['Operations dashboard','Interactive map','Local simulation'],'rebuilt public Site thumbnail',None,None),
'prismline-optics':('Commerce','An independent fictional optical design showcase with scroll-guided frame, lens-layer and profile chapters, three illustrated tints and local concept saving.',['Product story','Scroll chapters','Tint selector'],'rebuilt public Site thumbnail',None,None),
'velum-roadworks':('Commerce','An editorial fictional road bicycle showcase with a pinned three-chapter visual study, illustrated frame finishes and local concept saving.',['Product story','Scroll chapters','Finish selector'],'rebuilt public Site thumbnail',None,None),
'formshift-studio':('Interactive','A bold fictional creative portfolio with an original sculptural hero, opposing-scroll art strips, stacked project cards and a local brief builder.',['Creative portfolio','Scroll strips','Sticky project cards'],'rebuilt public Site thumbnail',None,None),
'morrow-korea':('Interactive','An illustrated Korean travel journal with layered dawn parallax, an interactive three-chapter itinerary, schematic map and local saving.',['Layered parallax','Travel journal','Itinerary chapters'],'rebuilt public Site thumbnail',None,None),
'kinetic-brief':('Interactive','A tactile curved reel of ten original illustrated product concepts, drag and keyboard navigation, optional stepping, and locally saved creative briefs.',['Curved carousel','Product concepts','Creative direction'],'rebuilt public Site thumbnail',None,None),
'marblelight-gallery':('Interactive','A spatial museum salon with three rotatable marble photographic reliefs, frosted glass, detail notes, room expansion and a local study book.',['Spatial interface','Photo relief','Museum experience'],'rebuilt public Site thumbnail',None,None),
'thread-and-bloom':('Commerce','A handmade floral showcase with six crochet bouquet palettes, knitted ribbon transitions, drifting petals and a scroll-led gallery gathering.',['Product carousel','Scroll journey','Textile motion'],'rebuilt public Site thumbnail',None,None),
'softwave-sound-studio':('Interactive','A tactile one-screen studio identity with a real-time furry ring, four colour moods, frosted glass and locally interactive controls.',['WebGL2','Procedural graphics','Interactive branding'],'rebuilt public Site thumbnail',None,None),
'willowglass-memory-pond':('Interactive','An immersive scroll descent into a spiral of photographs, ending at a peaceful koi pond where visitors collect nine floating memories.',['Scroll journey','Three.js','Interactive photography'],'rebuilt public Site thumbnail',None,None),
'silvergrain-photo-lab':('Interactive','An interactive fictional analogue film lab where visitors lift prints from a pocket, develop them under red light, and turn them over to reveal handwritten stories.',['Interactive photography','Canvas reveal','Editorial'],'rebuilt public Site thumbnail',None,None),
'potting-shed-workwear':('Commerce','A tactile fictional garden-workwear shop with a swaying garment rail, six interactive outfits and an animated tote basket.',['2D cut-outs','Interactive product rail','Commerce'],'rebuilt public Site thumbnail',None,None),
'marginalia-book-archive':('Interactive','A tactile 3D archive of twelve fictional hardbacks, interactive wave and shelf views, hinged covers and silent reading samples.',['Three.js','Interactive 3D','Editorial archive'],'rebuilt public Site thumbnail',None,None),
'cellular-observatory':('Interactive','An immersive fictional laboratory design study with animated 3D cells, a sample dashboard and interactive catalogue.',['Three.js','Scroll-driven 3D','Science visualisation'],'rebuilt public Site thumbnail',None,None),
'winterglass-atelier':('Commerce','A winter ornament showroom with scroll-led 3D product chapters, actual product imagery and an interactive local demo basket.',['Three.js','Scroll-driven 3D','Commerce'],'rebuilt public Site thumbnail',None,None),
'pearl-hearing-studio':('Interactive','A cinematic 3D product journey from a pearl charging case to touch controls and a glowing precision core.',['Three.js','Scroll-driven 3D','Product reveal'],'rebuilt public Site thumbnail',None,None),
'ocean-rider':('Interactive','A real-time 3D ocean ride with live breaking waves, responsive steering and interactive crew and wave controls.',['Three.js','Real-time 3D','Interactive ocean'],'rebuilt public Site thumbnail',None,None),
'kasumi-mountain-retreat':('Architecture','Made with Nano Banana 3. Walk through cedars, slide open paper screens and watch mist drift over a mountain lake.',['Nano Banana 3','Parallax','Ryokan'],'Forest path (desktop)',None,None),
'architectural-landscape':('Architecture','Layered landscapes. Exceptional perspectives.',['Parallax','Layered hero','Property'],'warm residence cutout','warm sunset sky',None),
'coffee-product-carousel':('Commerce','A considered product experience, down to the last detail.',['Product selector','Commerce','Editorial'],'01-caramel-cloud','hero-background-4k',None),
'clothes-rack-showroom':('Commerce','A 3D clothing showroom with two racks, a responsive camera and interactive product browsing.',['Three.js','3D showroom','Product browsing'],'approved showroom preview',None,None),
'orbital-portals':('Interactive','A cinematic portal to somewhere completely different.',['Canvas','Video transitions','Space'],'mercury',None,'mars bg'),
'alpine-editorial':('Architecture','An editorial escape with room to breathe.',['Hospitality','Editorial','Gallery'],'hero',None,None),
'electric-vehicle-explorer':('Interactive','Explore a product through motion, details and material.',['Hotspots','Product explorer','Video'],'exterior-polished',None,'hood-hover-forward'),
'tower-room-tours':('Architecture','From a floor in the sky to a room of your own.',['Floor selector','Room tours','Real estate'],'tower dawn plate',None,'mist loop'),
'cinematic-site-workflow':('Workflows','Turn a business brief into a connected visual story.',['Art direction','Scene planning','Replicate'],'small transparent product reference',None,None),
'desktop-mobile-workflow':('Workflows','One coherent experience. Every screen considered.',['Visual story','Responsive','Mobile direction'],'method reference image',None,None),
'lake-cabin-retreat':('Architecture','A cinematic architectural website built with Codex from a YouTube video reference.',['Codex','YouTube reference','Architecture'],'site screenshot',None,None),
'private-aviation-journey':('Interactive','Five deliberate camera moves. A quieter way to travel.',['Three.js','Camera stages','Aviation'],'charter poster',None,'charter loop'),
'racing-driver-profile':('Interactive','A driver story in depth, motion and racing detail.',['Depth portrait','Liquid reveal','Timeline'],'portrait color',None,None),
'cinematic-wipe-studio':('Interactive','One film. Three layers. Every transition considered.',['Video scrub','Geometric wipes','Film studio'],None,None,'continuous banner film'),
'point-cloud-companion':('Interactive','A character made of light. A product story in motion.',['Point cloud','Glass interface','Scroll choreography'],'reference preview poster',None,'reference preview loop'),
'curved-film-archive':('Interactive','Stories on a shelf, with a little depth.',['3D shelf','Sprite sheets','Film archive'],'cover sprite sheet (1744x2336)',None,None),
'rainy-harbour-penthouse':('Architecture','Black lacquer doors open onto a rain-lit harbour and a layered penthouse view.',['Cinematic intro','Layered typography','Real estate'],'mid','back',None),
'bird-species-atlas':('Interactive','An open stage for a closer look at the natural world.',['Three.js','Field guide','Specimen explorer'],'kingfisher illustration',None,None)}
existing_path=root/'app/library-data.json'
prior={item['id']:item for item in json.loads(existing_path.read_text(encoding='utf-8'))} if a.pack else {}
if a.pack and a.pack not in {item['id'] for item in catalog['reference_packs']}:p.error('Unknown pack')
packs=[]
for entry in sorted(catalog['reference_packs'],key=lambda p:list(meta).index(p['id']) if p['id'] in meta else 100):
 if a.pack and entry['id']!=a.pack:
  if entry['id'] in prior:packs.append(prior[entry['id']])
  continue
 if not entry.get('asset_manifest'):continue
 assets=json.loads((skill/entry['asset_manifest']).read_text(encoding='utf-8'))['assets']
 category,description,tags,primary,secondary,video=meta.get(entry['id'],('Other',entry['description'],[],assets[0]['role'] if assets else None,None,None))
 def find(role):return next((a['url'] for a in assets if a['role']==role),None) if role else None
 if primary and not find(primary):raise ValueError('Missing cover: '+entry['id']+'/'+primary)
 prompt=(skill/entry['index']).read_text(encoding='utf-8')
 references=examples.get(entry['id'],[])
 if references and not all(e['url'] in prompt for e in references):
  prompt=prompt.rstrip()+'\n\n## Live website reference\n\n'+'\n\n'.join('['+e['label']+']('+e['url']+')'+('\n\n'+e['note'] if e.get('note') else '') for e in references)+'\n'
 record={'id':entry['id'],'title':entry['title'],'description':description,'category':category,'tags':tags,'kind':'Workflow' if category=='Workflows' else 'Website','assets':assets,'prompt':prompt,'cover':{'primary':find(primary),'secondary':find(secondary),'video':find(video)},'readingMinutes':max(1,math.ceil(len(prompt.split())/200)),'imageCount':sum(a.get('type','').startswith('image/') or a['url'].lower().endswith(('.png','.jpg','.jpeg','.webp','.svg','.avif','.gif')) for a in assets),'videoCount':sum(a['url'].endswith('.mp4') for a in assets),'hasNotices':bool(entry.get('license_notice')) or entry['id']=='electric-vehicle-explorer'}
 record['noticePath']='/licenses/'+entry.get('license_notice','licenses/electric-vehicle-explorer.txt').rsplit('/',1)[1] if record['hasNotices'] else None
 record['noticeSource']=entry.get('license_notice','licenses/electric-vehicle-explorer.txt') if record['hasNotices'] else None
 record['youtubeVideos']=[{'label':s.get('label','Watch on YouTube'),'url':s['url']} for s in entry['sources'] if s.get('type')=='youtube']
 record['examples']=references
 record['fileCount']=len(assets)-record['imageCount']-record['videoCount']
 record['mediaStatus']=entry.get('media_status')
 packs.append(record)
 for folder,text,name in [('prompts',prompt,entry['id']+'.md'),('manifests',json.dumps({'title':entry['title'],'assets':assets},indent=2),entry['id']+'.json')]:
  dest=root/'public'/folder/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(text,encoding='utf-8',newline='\n')
 dest=root/'public/downloads'/(entry['id']+'.zip');dest.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('prompt.md',prompt);z.writestr('assets.json',json.dumps({'title':entry['title'],'assets':assets},indent=2))
  z.writestr('README.txt','Working prompt and linked asset map. Media files are hosted separately at the URLs in assets.json. Hosted copies do not grant new rights. Use the prompt as written, adapt it, or combine selected ideas. Replicate is the default for new media. Review new media in chat before publication. WordPress is optional.\n')
  if record['hasNotices']:z.write(skill/record['noticeSource'],'LICENSE-NOTICES.txt')
 if record['hasNotices']:
  notice=root/'public'/record['noticePath'].lstrip('/');notice.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(skill/record['noticeSource'],notice)
(root/'app/library-data.json').write_text(json.dumps(packs,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
notice=root/'public/licenses/electric-vehicle-explorer.txt';notice.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(skill/'licenses/electric-vehicle-explorer.txt',notice)
with zipfile.ZipFile(root/'public/downloads/studio-library-prompts.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in packs:
  z.write(root/'public/prompts'/(p['id']+'.md'),p['id']+'/prompt.md');z.write(root/'public/manifests'/(p['id']+'.json'),p['id']+'/assets.json')
 for p in packs:
  if p['hasNotices']:z.write(root/'public'/p['noticePath'].lstrip('/'),p['id']+'/LICENSE-NOTICES.txt')
 z.writestr('README.txt',f'Designer Site Studio\n\n{len(packs)} public working prompt packs and their linked asset maps. The {sum(len(p["assets"]) for p in packs)} media and support files remain hosted separately; this bundle contains their direct URLs, sizes and SHA-256 hashes. Private backup documents are excluded. Required notices accompany the relevant packs. No new rights to third-party media are granted.\n\nUse with Codex, Claude or your coding agent. Reuse prompts as written, adapt them or combine ideas. WordPress is optional; Replicate is the default for new media. Review new media in chat before publication.\n')
print(json.dumps({'packs':len(packs),'assets':sum(len(p['assets']) for p in packs)}))
