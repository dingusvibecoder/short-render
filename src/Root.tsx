import React from 'react';
import {Composition} from 'remotion';
import {Rich} from './rich/Full';
export const Root: React.FC = () => <Composition id="Rich" component={Rich} width={1080} height={1920} fps={30} durationInFrames={1600} />;
