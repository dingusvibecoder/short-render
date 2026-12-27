import React from 'react';
import {Composition} from 'remotion';
import {CatBox} from './catbox/Full';
export const Root: React.FC = () => <Composition id="CatBox" component={CatBox} width={1080} height={1920} fps={30} durationInFrames={450} />;
