import React from 'react';
import {Composition} from 'remotion';
import {Episode} from './Episode';
import {Episode2} from './Episode2';
import {Episode3} from './Episode3';
import tl from '../timeline.json';
import tl2 from '../timeline2.json';
import tl3 from '../timeline3.json';
// One composition per episode. Later episodes add their own timeline here.
export const Root: React.FC = () => (
  <>
    <Composition id="PelagiaEp1" component={Episode} width={1080} height={1920} fps={tl.fps} durationInFrames={tl.total} />
    <Composition id="PelagiaEp2" component={Episode2} width={1080} height={1920} fps={tl2.fps} durationInFrames={tl2.total} />
    <Composition id="PelagiaEp3" component={Episode3} width={1080} height={1920} fps={tl3.fps} durationInFrames={tl3.total} />
  </>
);
