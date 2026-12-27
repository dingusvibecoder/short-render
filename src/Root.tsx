import React from 'react';
import {Composition} from 'remotion';
import {Autocorrect} from './autocorrect/Full';
export const Root: React.FC = () => <Composition id="Autocorrect" component={Autocorrect} width={1080} height={1920} fps={30} durationInFrames={964} />;
