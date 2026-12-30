import {make} from '../story/engine';
import tl from './timeline.json';
import cuts from './cuts.json';
export const StVsub = make(tl, cuts, true);
