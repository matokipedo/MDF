/* DFLES content library: maize curriculum (sample v1.0).
   All text is SAMPLE content drafted from the Digital Extension 101 concept note.
   It must be technically validated by the PROMAS content team before field use.
   Media slots (video/audio/image) point to files that are produced locally; until then
   the app shows a labelled placeholder. Drop files into /media with the same names. */
window.DFLES_CONTENT = {
  version: "1.1.0-sample",
  // Crops the programme works with (Ed, 2026-11-29). Lessons exist for maize so far; the rest show "coming soon".
  cropGroups: [
    { id: "field", pt: "Culturas de campo", en: "Field crops" },
    { id: "horti", pt: "Horticultura", en: "Horticulture" }
  ],
  crops: [
    { id: "maize", group: "field", pt: "Milho", en: "Maize", ready: true },
    { id: "sesame", group: "field", pt: "Gergelim", en: "Sesame", ready: false },
    { id: "pigeonpea", group: "field", pt: "Feijão bóer", en: "Pigeon pea", ready: false },
    { id: "groundnut", group: "field", pt: "Amendoim", en: "Groundnuts", ready: false },
    { id: "tomato", group: "horti", pt: "Tomate", en: "Tomato", ready: false },
    { id: "cabbage", group: "horti", pt: "Repolho", en: "Cabbage", ready: false },
    { id: "onion", group: "horti", pt: "Cebola", en: "Onion", ready: false },
    { id: "leafy", group: "horti", pt: "Couve e verduras de folha", en: "Couve and leafy vegetables", ready: false }
  ],
  // Who does what (organogram). Numbers are the programme's targets.
  organogram: [
    { id: "agrodealer", icon: "🏪", pt: "Agro-revendedor (dono/gerente)", en: "Agrodealer (owner/manager)", what: { pt: "Contrata um técnico.", en: "Contracts a technician." } },
    { id: "technician", icon: "🧑‍🔧", pt: "Técnico", en: "Technician", what: { pt: "Forma os agricultores líderes de um distrito.", en: "Trains the lead farmers in a district." } },
    { id: "lead_farmer", icon: "🌽", pt: "Agricultor líder", en: "Lead farmer", what: { pt: "Monta uma machamba de demonstração e forma os agricultores da sua comunidade. 300 agricultores líderes em 11 distritos.", en: "Sets up a demo plot and trains farmers in the community. 300 lead farmers in 11 districts." } },
    { id: "farmer", icon: "👩‍🌾", pt: "Agricultor", en: "Farmer", what: { pt: "Participa nas formações: normalmente 8 a 25 agricultores por formação.", en: "Joins the trainings: usually 8 to 25 farmers per training." } }
  ],
  targets: { leadFarmers: 300, districts: 11, groupMin: 8, groupMax: 25 },
  // Farming season: starts in November (December in some regions), ends around April/May.
  season: { startMonth: 11, lateStartMonth: 12, endMonth: 5, range: { pt: "Nov/Dez → Abr/Mai", en: "Nov/Dec → Apr/May" },
    text: { pt: "A época agrícola começa em Novembro (Dezembro nalgumas regiões) e termina por volta de Abril/Maio.", en: "The farming season starts in November (December in some regions) and ends around April/May." },
    off: { pt: "Fora da época. Prepare a próxima: a época começa em Novembro.", en: "Off-season. Get ready for the next one: the season starts in November." } },
  // Crop calendar: weeks relative to planting (negative = before planting)
  calendar: [
    { from: -4, to: -1, stage: { pt: "Preparação da terra", en: "Land preparation" }, module: "m1" },
    { from: 0, to: 0, stage: { pt: "Sementeira", en: "Planting" }, module: "m2" },
    { from: 1, to: 2, stage: { pt: "1–2 semanas", en: "1–2 weeks" }, module: "m3", focus: { pt: "Retancha e germinação", en: "Gap filling and germination" } },
    { from: 3, to: 4, stage: { pt: "3–4 semanas", en: "3–4 weeks" }, module: "m3", focus: { pt: "Sacha e adubação", en: "Weeding and fertiliser" } },
    { from: 5, to: 7, stage: { pt: "5–7 semanas", en: "5–7 weeks" }, module: "m4", focus: { pt: "Pragas e maneio", en: "Pests and crop care" } },
    { from: 8, to: 11, stage: { pt: "Floração", en: "Flowering" }, module: "m4", focus: { pt: "Proteção e humidade", en: "Protection and moisture" } },
    { from: 12, to: 20, stage: { pt: "Maturação", en: "Maturity" }, module: "m5" }
  ],
  // The standard training structure, the same for every module
  steps: [
    { id: "introduce", icon: "🔊", pt: "Apresentar", en: "Introduce", hint: { pt: "Toque o áudio ou vídeo curto.", en: "Play the short audio or video." } },
    { id: "explain", icon: "🖼️", pt: "Explicar", en: "Explain", hint: { pt: "Use as imagens e exemplos locais.", en: "Use the pictures and local examples." } },
    { id: "demonstrate", icon: "🌱", pt: "Demonstrar", en: "Demonstrate", hint: { pt: "Vamos à machamba de demonstração.", en: "Walk to the demonstration plot." } },
    { id: "practice", icon: "✋", pt: "Praticar", en: "Practice", hint: { pt: "Cada agricultor faz com as próprias mãos.", en: "Every farmer does it with their own hands." } },
    { id: "check", icon: "❓", pt: "Verificar", en: "Check", hint: { pt: "Faça 2 ou 3 perguntas simples.", en: "Ask two or three simple questions." } },
    { id: "reinforce", icon: "🏠", pt: "Reforçar", en: "Reinforce", hint: { pt: "Partilhe o lembrete para levar para casa.", en: "Share the take-home reminder." } }
  ],
  modules: [
    {
      id: "m1", crop: "maize", n: 1, color: "#8a6d3b",
      title: { pt: "Preparar para semear", en: "Preparing for planting" },
      topics: [
        { pt: "Escolher a terra certa", en: "Choosing suitable land" },
        { pt: "Preparar a terra", en: "Land preparation" },
        { pt: "Escolher boa semente", en: "Seed selection" },
        { pt: "Saber quando semear", en: "Understanding planting conditions" }
      ],
      media: [
        { type: "video", file: "m1-land.mp4", secs: 90, title: { pt: "Escolher e preparar a terra", en: "Select and prepare land" } },
        { type: "video", file: "m1-seed.mp4", secs: 75, title: { pt: "Boa semente vs má semente", en: "Good seed vs bad seed" } },
        { type: "audio", file: "m1-explain", secs: 120, title: { pt: "Explicação em língua local", en: "Explanation in local language" } },
        { type: "image", file: "m1-guide.png", title: { pt: "Guia ilustrado", en: "Illustrated guide" } }
      ],
      demo: [
        { pt: "Mostre a terra limpa sem restos de capim.", en: "Show cleared land with no grass residue." },
        { pt: "Compare semente boa (cheia, sem furos) com semente má.", en: "Compare good seed (full, no holes) with bad seed." }
      ],
      observe: { pt: "Os agricultores conseguem separar boa semente da má?", en: "Can farmers separate good seed from bad?" },
      mistakes: [{ pt: "Semear sem a chuva estar firme.", en: "Planting before the rains are established." }],
      questions: [
        { pt: "Como reconhece uma boa semente?", en: "How do you recognise good seed?" },
        { pt: "Quando é a altura certa para semear?", en: "When is the right time to plant?" }
      ],
      takehome: { pt: "Semente boa + terra limpa + chuva firme = bom começo.", en: "Good seed + clean land + steady rain = good start." }
    },
    {
      id: "m2", crop: "maize", n: 2, color: "#5b7f2b",
      title: { pt: "Semear correctamente", en: "Planting correctly" },
      topics: [
        { pt: "Profundidade da sementeira", en: "Planting depth" },
        { pt: "Espaçamento entre linhas e covas", en: "Row and plant spacing" },
        { pt: "Duas sementes por cova", en: "Two seeds per station" },
        { pt: "Adubo de fundo", en: "Basal fertiliser application" }
      ],
      media: [
        { type: "video", file: "m2-spacing.mp4", secs: 90, title: { pt: "Espaçamento com corda marcada", en: "Spacing with a marked rope" } },
        { type: "image", file: "m2-spacing.png", title: { pt: "Guia de espaçamento", en: "Spacing guide" } },
        { type: "audio", file: "m2-explain", secs: 90, title: { pt: "Explicação em língua local", en: "Explanation in local language" } }
      ],
      demo: [
        { pt: "Marque linhas com uma corda e paus medidos.", en: "Mark rows with a rope and measured sticks." },
        { pt: "Use uma tampa de garrafa como medida de adubo por cova.", en: "Use a bottle cap as the fertiliser measure per station." },
        { pt: "Mostre a profundidade com uma medida de dedo (a validar).", en: "Show depth using a finger measure (to validate)." }
      ],
      observe: { pt: "Cada agricultor consegue marcar uma linha com o espaçamento certo?", en: "Can each farmer mark a row at the right spacing?" },
      mistakes: [
        { pt: "Pôr muitas sementes na mesma cova.", en: "Putting many seeds in one station." },
        { pt: "Adubo a tocar directamente na semente.", en: "Fertiliser touching the seed directly." }
      ],
      questions: [
        { pt: "Quantas sementes vão em cada cova?", en: "How many seeds go in each station?" },
        { pt: "Mostre-me o espaçamento com a corda.", en: "Show me the spacing with the rope." },
        { pt: "Porque é que o adubo não deve tocar na semente?", en: "Why should fertiliser not touch the seed?" }
      ],
      takehome: { pt: "Corda marcada, 2 sementes, 1 tampa de adubo ao lado.", en: "Marked rope, 2 seeds, 1 cap of fertiliser beside it." }
    },
    {
      id: "m3", crop: "maize", n: 3, color: "#2f7a5b",
      title: { pt: "Cuidados iniciais da cultura", en: "Early crop management" },
      topics: [
        { pt: "Retancha (preencher falhas)", en: "Gap filling" },
        { pt: "Sacha a tempo", en: "Timely weeding" },
        { pt: "Adubação de cobertura", en: "Top dressing" },
        { pt: "Identificar pragas cedo", en: "Early pest identification" }
      ],
      media: [
        { type: "video", file: "m3-weeding.mp4", secs: 80, title: { pt: "Sacha: quando e como", en: "Weeding: when and how" } },
        { type: "image", file: "m3-pests.png", title: { pt: "Fotos de pragas comuns", en: "Common pest pictures" } },
        { type: "audio", file: "m3-explain", secs: 100, title: { pt: "Lição em áudio", en: "Audio lesson" } }
      ],
      demo: [
        { pt: "Mostre uma linha sachada ao lado de uma linha com capim.", en: "Show a weeded row beside a weedy row." },
        { pt: "Mostre onde pôr o adubo de cobertura.", en: "Show where to place top-dressing fertiliser." }
      ],
      observe: { pt: "Os agricultores vêem a diferença entre linha sachada e não sachada?", en: "Do farmers see the difference between weeded and unweeded rows?" },
      mistakes: [{ pt: "Sachar tarde, quando o capim já está alto.", en: "Weeding late, when weeds are already tall." }],
      questions: [
        { pt: "Quando deve fazer a primeira sacha?", en: "When should you do the first weeding?" },
        { pt: "O que faz quando uma cova não germinou?", en: "What do you do when a station did not germinate?" }
      ],
      takehome: { pt: "Sacha cedo. Preenche as falhas. Olha as folhas cada semana.", en: "Weed early. Fill gaps. Check the leaves every week." }
    },
    {
      id: "m4", crop: "maize", n: 4, color: "#a0412d",
      title: { pt: "Proteção da cultura", en: "Crop protection" },
      topics: [
        { pt: "Identificar a lagarta do funil do milho", en: "Fall armyworm identification" },
        { pt: "Observar e monitorar", en: "Scouting and monitoring" },
        { pt: "Maneio integrado de pragas", en: "Integrated pest management" },
        { pt: "Uso seguro de pesticidas", en: "Safe and appropriate pesticide use" }
      ],
      media: [
        { type: "image", file: "m4-faw.png", title: { pt: "Sinais da lagarta do funil", en: "Fall armyworm signs" } },
        { type: "video", file: "m4-scouting.mp4", secs: 90, title: { pt: "Como observar a machamba em W", en: "Scouting the field in a W" } },
        { type: "video", file: "m4-safety.mp4", secs: 70, title: { pt: "Segurança com pesticidas", en: "Pesticide safety" } }
      ],
      demo: [
        { pt: "Caminhe em forma de W e conte plantas com furos nas folhas.", en: "Walk in a W shape and count plants with leaf holes." },
        { pt: "Mostre o equipamento de proteção (luvas, máscara).", en: "Show protective equipment (gloves, mask)." }
      ],
      observe: { pt: "Os agricultores reconhecem os sinais da lagarta no funil?", en: "Do farmers recognise fall armyworm signs in the whorl?" },
      mistakes: [
        { pt: "Pulverizar sem confirmar a praga com o técnico.", en: "Spraying without confirming the pest with the technician." },
        { pt: "Usar a embalagem do pesticida para guardar água.", en: "Reusing pesticide containers for water." }
      ],
      questions: [
        { pt: "Que sinais mostram a lagarta do funil?", en: "What signs show fall armyworm?" },
        { pt: "A quem pergunta antes de pulverizar?", en: "Who do you ask before spraying?" }
      ],
      takehome: { pt: "Observe em W cada semana. Dúvida? Foto para o técnico antes de pulverizar.", en: "Scout in a W every week. Unsure? Photo to the technician before spraying." }
    },
    {
      id: "m5", crop: "maize", n: 5, color: "#b8860b",
      title: { pt: "Colheita e comercialização", en: "Harvesting and marketing" },
      topics: [
        { pt: "Colher na altura certa", en: "Harvesting at the correct stage" },
        { pt: "Secagem e humidade", en: "Drying and moisture management" },
        { pt: "Seleção e armazenamento", en: "Sorting and storage" },
        { pt: "Qualidade do grão e venda", en: "Grain quality and marketing" }
      ],
      media: [
        { type: "video", file: "m5-harvest.mp4", secs: 80, title: { pt: "Quando o milho está pronto", en: "When maize is ready" } },
        { type: "video", file: "m5-storage.mp4", secs: 90, title: { pt: "Secar e guardar bem", en: "Dry and store well" } }
      ],
      demo: [
        { pt: "Mostre a camada preta na base do grão (maturação).", en: "Show the black layer at the base of the grain (maturity)." },
        { pt: "Teste de secagem: morder o grão / agitar com sal numa garrafa.", en: "Dryness test: bite the grain / shake with salt in a bottle." }
      ],
      observe: { pt: "Os agricultores conseguem dizer se o grão está seco?", en: "Can farmers tell if the grain is dry?" },
      mistakes: [{ pt: "Guardar grão húmido, que ganha bolor.", en: "Storing damp grain, which goes mouldy." }],
      questions: [
        { pt: "Como sabe que o milho está pronto para colher?", en: "How do you know maize is ready to harvest?" },
        { pt: "Mostre-me o teste do sal.", en: "Show me the salt test." }
      ],
      takehome: { pt: "Colha maduro, seque bem, guarde limpo, venda pela qualidade.", en: "Harvest ripe, dry well, store clean, sell on quality." }
    }
  ]
};
