import React from 'react';
import {Composition} from 'remotion';
import {Hole} from './hole/Full';
export const Root: React.FC = () => <Composition id="Hole" component={Hole} width={1080} height={1920} fps={30} durationInFrames={592} />;
