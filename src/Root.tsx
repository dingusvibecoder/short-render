import React from 'react';
import {Composition} from 'remotion';
import {Rig} from './claw/Full';
export const Root: React.FC = () => <Composition id="Rig" component={Rig} width={1080} height={1920} fps={30} durationInFrames={983} />;
