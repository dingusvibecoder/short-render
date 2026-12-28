import React from 'react';
import {Composition} from 'remotion';
import {ExStorm} from './ex-storm/Full';
export const Root: React.FC = () => <Composition id="ExStorm" component={ExStorm} width={1080} height={1920} fps={30} durationInFrames={1053} />;
