// Jad Tak look: each chapter has its own grade, so cards change with the story instead of sitting on one flat colour.
export type Grade = {name: string; deep: string; mid: string; accent: string; light: string};

export const GRADES: Grade[] = [
  {name: 'dusk', deep: '#160d07', mid: '#4a2a14', accent: '#e8a64a', light: '#ffd9a0'}, // opening: a cinema at dusk
  {name: 'mist', deep: '#081418', mid: '#1f3c44', accent: '#9fd0c6', light: '#d8f0ea'}, // the record: hills, paper, cold light
  {name: 'saffron', deep: '#1a0b06', mid: '#5a2412', accent: '#f0a04a', light: '#ffd8a8'}, // the remembered words
  {name: 'forest', deep: '#07130c', mid: '#1d3a26', accent: '#d9b75c', light: '#f4e2a6'}, // Kainchi
  {name: 'travel', deep: '#100c1c', mid: '#33264d', accent: '#e2b27c', light: '#f6dcc0'}, // how the belief travelled
  {name: 'temple', deep: '#070a1c', mid: '#1c2552', accent: '#e8c56a', light: '#fbe8b0'}, // meanings
  {name: 'cinema', deep: '#14060a', mid: '#4a141e', accent: '#ef6a52', light: '#ffc6b4'}, // the film
  {name: 'dawn', deep: '#140f08', mid: '#4a3a1c', accent: '#f2c879', light: '#fff0c8'}, // the answer
];

export const FONT_HEAD = 'Eczar';
export const FONT_BODY = 'Mukta';
export const INK = '#2a1d10';
export const CREAM = '#f6ecd6';
