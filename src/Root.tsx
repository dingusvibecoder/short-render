import React from 'react';
import {Composition} from 'remotion';
import {TownB} from './townb/Full';
export const Root: React.FC = () => <Composition id="TownB" component={TownB} width={1080} height={1920} fps={30} durationInFrames={1209} />;
