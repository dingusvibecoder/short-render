import React from 'react';
import {Composition} from 'remotion';
import {FlyVid} from './fly/Full';
export const Root: React.FC = () => <Composition id="FlyVid" component={FlyVid} width={1080} height={1920} fps={30} durationInFrames={450} />;
