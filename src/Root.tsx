import React from 'react';
import {Composition} from 'remotion';
import {Hungry} from './hungry/Full';
export const Root: React.FC = () => <Composition id="Hungry" component={Hungry} width={1080} height={1920} fps={30} durationInFrames={983} />;
