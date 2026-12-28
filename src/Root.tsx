import React from 'react';
import {Composition} from 'remotion';
import {Snack} from './snack/Full';
export const Root: React.FC = () => <Composition id="Snack" component={Snack} width={1080} height={1920} fps={30} durationInFrames={967} />;
