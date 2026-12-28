import React from 'react';
import {Composition} from 'remotion';
import {ExZipper} from './ex-zipper/Full';
export const Root: React.FC = () => <Composition id="ExZipper" component={ExZipper} width={1080} height={1920} fps={30} durationInFrames={1048} />;
