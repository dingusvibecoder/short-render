import {make} from '../story/engine';
import tl from './timeline.json';
import cuts from './cuts.json';
export const StZcurtains = make(tl, cuts, true);
