import React from 'react';
import {Composition} from 'remotion';
import {Kay} from './kay/Full';
export const Root: React.FC = () => <Composition id="Kay" component={Kay} width={1080} height={1920} fps={30} durationInFrames={450} />;
