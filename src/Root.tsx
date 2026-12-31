import React from 'react';
import {Composition} from 'remotion';
import {TownA} from './towna/Full';
export const Root: React.FC = () => <Composition id="TownA" component={TownA} width={1080} height={1920} fps={30} durationInFrames={1124} />;
