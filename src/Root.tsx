import React from 'react';
import {Composition} from 'remotion';
import {PairVid} from './pair/Full';
export const Root: React.FC = () => <Composition id="PairVid" component={PairVid} width={1080} height={1920} fps={30} durationInFrames={432} />;
