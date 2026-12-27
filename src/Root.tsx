import React from 'react';
import {Composition} from 'remotion';
import {Wire} from './wire/Full';
export const Root: React.FC = () => <Composition id="Wire" component={Wire} width={1080} height={1920} fps={30} durationInFrames={1103} />;
