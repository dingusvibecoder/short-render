import React from 'react';
import {Composition} from 'remotion';
import {Planets} from './planets/Full';
export const Root: React.FC = () => <Composition id="Planets" component={Planets} width={1080} height={1920} fps={30} durationInFrames={684} />;
