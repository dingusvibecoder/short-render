import {make} from '../story/engine';
import tl from './timeline.json';
import cuts from './cuts.json';
export const StTmoon = make(tl, cuts, true);
