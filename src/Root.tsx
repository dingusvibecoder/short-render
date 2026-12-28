import React from 'react';
import {Composition} from 'remotion';
import {ExBplane} from './ex-bplane/Full';
export const Root: React.FC = () => <Composition id="ExBplane" component={ExBplane} width={1080} height={1920} fps={30} durationInFrames={1063} />;
