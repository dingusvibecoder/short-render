import React from 'react';
import {Composition} from 'remotion';
import {Trade} from './trade/Full';
export const Root: React.FC = () => <Composition id="Trade" component={Trade} width={1080} height={1920} fps={30} durationInFrames={1197} />;
