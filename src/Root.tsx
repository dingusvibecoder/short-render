import React from 'react';
import {Composition} from 'remotion';
import {SunVid} from './sun/Full';
export const Root: React.FC = () => <Composition id="SunVid" component={SunVid} width={1080} height={1920} fps={30} durationInFrames={703} />;
