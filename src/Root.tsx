import React from 'react';
import {Composition} from 'remotion';
import {Air} from './air/Full';
export const Root: React.FC = () => <Composition id="Air" component={Air} width={1080} height={1920} fps={30} durationInFrames={706} />;
