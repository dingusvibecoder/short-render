import React from 'react';
import {Composition} from 'remotion';
import {BHouse} from './b-house/Full';
export const Root: React.FC = () => <Composition id="BHouse" component={BHouse} width={1080} height={1920} fps={30} durationInFrames={1338} />;
