import React from 'react';
import {Composition} from 'remotion';
import {ExZoom} from './ex-zoom/Full';
export const Root: React.FC = () => <Composition id="ExZoom" component={ExZoom} width={1080} height={1920} fps={30} durationInFrames={933} />;
