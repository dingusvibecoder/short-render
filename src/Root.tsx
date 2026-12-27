import React from 'react';
import {Composition} from 'remotion';
import {ShowerVid} from './shower/Full';
export const Root: React.FC = () => <Composition id="ShowerVid" component={ShowerVid} width={1080} height={1920} fps={30} durationInFrames={456} />;
