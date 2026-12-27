import React from 'react';
import {Composition} from 'remotion';
import {Beg} from './beg/Full';
export const Root: React.FC = () => <Composition id="Beg" component={Beg} width={1080} height={1920} fps={30} durationInFrames={1650} />;
