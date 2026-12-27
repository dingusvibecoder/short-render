import React from 'react';
import {Composition} from 'remotion';
import {Drink} from './can/Full';
export const Root: React.FC = () => <Composition id="Drink" component={Drink} width={1080} height={1920} fps={30} durationInFrames={1103} />;
