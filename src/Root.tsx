import React from 'react';
import {Composition} from 'remotion';
import {W16} from './w16/Full';
export const Root: React.FC = () => <Composition id="W16" component={W16} width={1080} height={1920} fps={30} durationInFrames={1499} />;
